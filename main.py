import time
import config
from logger import logger
from bybit_client import BybitClient
from data_handler import process_kline_data, create_features, prepare_data_for_prediction
from strategy import TradingStrategy
from risk_manager import calculate_trade_parameters

def run_bot():
    logger.info("Starting trading bot...")
    
    client = BybitClient()
    strategy = TradingStrategy()

    if strategy.model is None:
        logger.error("Model not loaded. Bot cannot run. Please train the model first by running train_model.py")
        return

    while True:
        try:
            logger.info("--- Starting new trading cycle ---")
            
            open_positions = client.get_open_positions(config.SYMBOL)
            if open_positions:
                logger.info(f"Existing position found: {open_positions}. Skipping new trade check for now.")
                time.sleep(60) 
                continue

            logger.info(f"Fetching latest kline data for {config.SYMBOL}...")
            kline_data = client.get_kline_data(config.SYMBOL, config.TIMEFRAME, limit=config.LOOKBACK_PERIOD + 100)
            
            if not kline_data or len(kline_data) < config.LOOKBACK_PERIOD + 100:
                logger.warning("Not enough data fetched. Retrying in 60 seconds.")
                time.sleep(60)
                continue

            df = process_kline_data(kline_data)
            df_with_features = create_features(df.copy())
            
            prediction_data = prepare_data_for_prediction(df_with_features, config.LOOKBACK_PERIOD)
            
            signal = strategy.generate_signal(prediction_data)
            logger.info(f"Generated Signal: {signal}")

            if signal != 'HOLD':
                current_price = df['close'].iloc[-1]
                stop_loss, take_profit = calculate_trade_parameters(current_price, signal)
                
                logger.info(f"Attempting to place {signal} order for {config.QTY_PER_TRADE} {config.SYMBOL} at market price.")
                
                order_result = client.place_order(
                    symbol=config.SYMBOL,
                    side=signal,
                    order_type="Market",
                    qty=config.QTY_PER_TRADE,
                    stop_loss=stop_loss,
                    take_profit=take_profit
                )

                if order_result:
                    logger.info("Trade executed. Waiting for the next full candle period.")
                    time.sleep(int(config.TIMEFRAME) * 60)
                else:
                    logger.error("Failed to execute trade.")
                    time.sleep(60)
            else:
                logger.info("Signal is HOLD. No action taken.")
                sleep_duration = int(config.TIMEFRAME) * 60 
                logger.info(f"Sleeping for {sleep_duration / 60} minutes until next check.")
                time.sleep(sleep_duration)

        except Exception as e:
            logger.error(f"An error occurred in the main loop: {e}", exc_info=True)
            time.sleep(60)

if __name__ == "__main__":
    run_bot()