# data_handler.py
import pandas as pd
import numpy as np
from ta import add_all_ta_features
from sklearn.preprocessing import MinMaxScaler
from logger import logger

def process_kline_data(kline_list):
    """Converts Bybit kline data into a pandas DataFrame."""
    columns = ['timestamp', 'open', 'high', 'low', 'close', 'volume', 'turnover']
    df = pd.DataFrame(kline_list, columns=columns)
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    df.set_index('timestamp', inplace=True)
    df = df.astype(float)
    df.sort_index(inplace=True)
    return df

def create_features(df):
    """Adds technical indicators to the DataFrame."""
    try:
        # Using the 'ta' library to add a comprehensive set of indicators
        df = add_all_ta_features(
            df, open="open", high="high", low="low", close="close", volume="volume", fillna=True
        )
        logger.info("Technical analysis features created.")
        return df
    except Exception as e:
        logger.error(f"Error creating features: {e}")
        return df

def prepare_data_for_prediction(df, lookback_period):
    """Scales and reshapes data for the LSTM model."""
    try:
        # Load the feature list saved during training
        try:
            with open('saved_models/feature_columns.txt', 'r') as f:
                feature_columns = f.read().splitlines()
        except FileNotFoundError:
            logger.error("feature_columns.txt not found. Please train the model first.")
            return None
        
        df_features = df[feature_columns]

        scaler = MinMaxScaler(feature_range=(0, 1))
        scaled_data = scaler.fit_transform(df_features.tail(lookback_period))
        
        X_pred = np.reshape(scaled_data, (1, scaled_data.shape[0], scaled_data.shape[1]))
        logger.info("Data prepared for prediction.")
        return X_pred
    except Exception as e:
        logger.error(f"Error preparing data for prediction: {e}")
        return None