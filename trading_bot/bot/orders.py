from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from .logging_config import logger

def place_order(client: Client, symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None) -> dict:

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
            response = client.futures_create_order(**order_params)
        elif order_type == 'STOP_MARKET':
            order_params['triggerPrice'] = stop_price
            order_params['algoType'] = 'CONDITIONAL'
            logger.debug(f"Request parameters: {order_params}")
            # Binance Futures testnet requires algo endpoints for STOP_MARKET
            response = client._request_futures_api('post', 'algoOrder', True, data=order_params)
        else:
            logger.debug(f"Request parameters: {order_params}")
            response = client.futures_create_order(**order_params)
        
        order_id = response.get('orderId') or response.get('algoId')
        logger.info(f"Order placed successfully: Order ID {order_id}")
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
