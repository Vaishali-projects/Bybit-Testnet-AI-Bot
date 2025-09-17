# strategy.py
import tensorflow as tf
from logger import logger
import numpy as np

class TradingStrategy:
    def __init__(self, model_path='saved_models/lstm_model.h5'):
        try:
            self.model = tf.keras.models.load_model(model_path)
            logger.info("Trading model loaded successfully.")
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            self.model = None

    def generate_signal(self, processed_data):
        """
        Generates a trading signal based on model prediction.
        Returns: 'Buy', 'Sell', or 'HOLD'
        """
        if self.model is None or processed_data is None:
            return 'HOLD'
        
        try:
            # Prediction returns a probability (0 to 1)
            prediction = self.model.predict(processed_data)[0][0]
            logger.info(f"Model prediction (probability of price increase): {prediction:.4f}")

            # Define thresholds for taking action
            if prediction > 0.65: # High confidence of price increase
                return 'Buy'
            elif prediction < 0.35: # High confidence of price decrease
                return 'Sell'
            else:
                return 'HOLD' # Not confident enough
                
        except Exception as e:
            logger.error(f"Error during signal generation: {e}")
            return 'HOLD'