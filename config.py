# config.py
import os
from dotenv import load_dotenv

load_dotenv()

# API Credentials
API_KEY = os.getenv("BYBIT_API_KEY")
API_SECRET = os.getenv("BYBIT_API_SECRET")

# Bybit API URLs
BYBIT_TESTNET_URL = "https://api-testnet.bybit.com"

# Trading Parameters
SYMBOL = "BTCUSDT"
TIMEFRAME = "15"  # 15-minute timeframe
QTY_PER_TRADE = 0.001  # Quantity of BTC to trade

# Risk Management
STOP_LOSS_PERCENT = 0.02  # 2% stop loss
TAKE_PROFIT_PERCENT = 0.05 # 5% take profit
RISK_PER_TRADE = 0.01 # Risk 1% of account balance per trade

# Model Parameters
LOOKBACK_PERIOD = 60 # Number of past candles to use for prediction