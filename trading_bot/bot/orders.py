from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from .logging_config import logger

def place_order(client: Client, symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> dict:

    logger.info(f"Preparing to place {order_type} {side} order for {quantity} {symbol}")
    
    try:
        order_params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': quantity
        }

        if order_type == 'LIMIT':
            order_params['price'] = price
            order_params['timeInForce'] = 'GTC'

        logger.debug(f"Request parameters: {order_params}")
        
        # order place
        response = client.futures_create_order(**order_params)
        
        logger.info(f"Order placed successfully: Order ID {response.get('orderId')}")
        logger.debug(f"Response: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Exception: {e.status_code} - {e.message}")
        raise
    except BinanceOrderException as e:
        logger.error(f"Binance Order Exception: {e.status_code} - {e.message}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error while placing order: {e}")
        raise
