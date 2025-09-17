# bybit_client.py
from pybit.unified_trading import HTTP
import config
from logger import logger

class BybitClient:
    def __init__(self):
        try:
            self.session = HTTP(
                testnet=True,
                api_key=config.API_KEY,
                api_secret=config.API_SECRET,
            )
            logger.info("Bybit client initialized successfully.")
        except Exception as e:
            logger.error(f"Error initializing Bybit client: {e}")
            raise

    def get_kline_data(self, symbol, interval, limit=200):
        try:
            response = self.session.get_kline(
                category="linear",
                symbol=symbol,
                interval=interval,
                limit=limit
            )
            if response['retCode'] == 0:
                return response['result']['list']
            else:
                logger.error(f"Error fetching kline data: {response['retMsg']}")
                return None
        except Exception as e:
            logger.error(f"Exception fetching kline data: {e}")
            return None

    def place_order(self, symbol, side, order_type, qty, price=None, stop_loss=None, take_profit=None):
        params = {
            "category": "linear",
            "symbol": symbol,
            "side": side, # "Buy" or "Sell"
            "orderType": order_type, # "Market" or "Limit"
            "qty": str(qty),
        }
        if price:
            params["price"] = str(price)
        if stop_loss:
            params["stopLoss"] = str(stop_loss)
        if take_profit:
            params["takeProfit"] = str(take_profit)
            
        try:
            response = self.session.place_order(**params)
            if response['retCode'] == 0:
                logger.info(f"Order placed successfully: {response['result']}")
                return response['result']
            else:
                logger.error(f"Error placing order: {response['retMsg']}")
                return None
        except Exception as e:
            logger.error(f"Exception placing order: {e}")
            return None

    def get_open_positions(self, symbol):
        try:
            response = self.session.get_positions(
                category="linear",
                symbol=symbol,
            )
            if response['retCode'] == 0:
                # Filter for positions that actually have a size
                return [p for p in response['result']['list'] if float(p.get('size', 0)) > 0]
            else:
                logger.error(f"Error getting positions: {response['retMsg']}")
                return []
        except Exception as e:
            logger.error(f"Exception getting positions: {e}")
            return []