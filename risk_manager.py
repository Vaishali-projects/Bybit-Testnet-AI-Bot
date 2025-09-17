# risk_manager.py
from logger import logger
import config

def calculate_trade_parameters(entry_price, side):
    """Calculates Stop Loss and Take Profit levels."""
    if side == 'Buy':
        stop_loss = entry_price * (1 - config.STOP_LOSS_PERCENT)
        take_profit = entry_price * (1 + config.TAKE_PROFIT_PERCENT)
    elif side == 'Sell':
        stop_loss = entry_price * (1 + config.STOP_LOSS_PERCENT)
        take_profit = entry_price * (1 - config.TAKE_PROFIT_PERCENT)
    else:
        return None, None
    
    # Round to a reasonable number of decimal places for the API
    stop_loss = round(stop_loss, 1)
    take_profit = round(take_profit, 1)
    
    logger.info(f"Calculated for {side} at {entry_price:.2f}: SL={stop_loss:.2f}, TP={take_profit:.2f}")
    return stop_loss, take_profit