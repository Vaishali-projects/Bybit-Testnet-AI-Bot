import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from data_handler import process_kline_data, create_features
from bybit_client import BybitClient
import config
import os

LOOKBACK_PERIOD = 60
PREDICTION_HORIZON = 5
TARGET_COLUMN = 'future_price_change'

def create_dataset(df, lookback_period, prediction_horizon):
    df[TARGET_COLUMN] = (df['close'].shift(-prediction_horizon) - df['close']) / df['close']
    df['target'] = (df[TARGET_COLUMN] > 0.005).astype(int) # Binary target: 1 if up, 0 if not
    df.dropna(inplace=True)

    feature_df = df.drop(['open', 'high', 'low', 'close', 'volume', 'turnover', TARGET_COLUMN, 'target'], axis=1)
    feature_columns = feature_df.columns.tolist()

    scaler = MinMaxScaler(feature_range=(0, 1))
    scaled_features = scaler.fit_transform(feature_df)

    X, y = [], []
    for i in range(lookback_period, len(scaled_features)):
        X.append(scaled_features[i-lookback_period:i])
        y.append(df['target'].iloc[i])
        
    return np.array(X), np.array(y), feature_columns

def build_model(input_shape):
    model = Sequential([
        LSTM(units=50, return_sequences=True, input_shape=input_shape),
        Dropout(0.2),
        LSTM(units=50, return_sequences=False),
        Dropout(0.2),
        Dense(units=25),
        Dense(units=1, activation='sigmoid')
    ])
    model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    return model

if __name__ == '__main__':
    print("Starting model training process...")
    client = BybitClient()
    kline_data = client.get_kline_data(config.SYMBOL, config.TIMEFRAME, limit=1000)
    
    if not kline_data:
        print("Failed to fetch data for training. Exiting.")
        exit()

    df = process_kline_data(kline_data)
    df_features = create_features(df)
    
    X, y, feature_columns = create_dataset(df_features, LOOKBACK_PERIOD, PREDICTION_HORIZON)

    if len(X) == 0:
        print("Not enough data to create a training set. Fetch more data. Exiting.")
        exit()

    print(f"Created dataset with shape X: {X.shape} and y: {y.shape}")
    model = build_model(input_shape=(X.shape[1], X.shape[2]))
    model.summary()
    
    print("Training model...")
    model.fit(X, y, batch_size=32, epochs=50)

    if not os.path.exists('saved_models'):
        os.makedirs('saved_models')
        
    model.save('saved_models/lstm_model.h5')
    print("Model trained and saved to saved_models/lstm_model.h5")

    with open('saved_models/feature_columns.txt', 'w') as f:
        for col in feature_columns:
            f.write(f"{col}\n")
    print("Feature columns saved.")