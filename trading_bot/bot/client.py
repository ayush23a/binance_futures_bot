from bot import validators
import os
from binance.client import Client
from binance.exceptions import BinanceAPIException
from dotenv import load_dotenv
from .logging_config import logger

def get_binance_client() -> Client:
    """
    Initializes and returns a Binance Client connected to Futures Testnet.
    """
    load_dotenv()
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        logger.error("API credentials missing in .env file.")
        raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in .env")

    try:
        # Initialize client with testnet=True
        client = Client(api_key, api_secret, testnet=True)
        
        # Override URL to https://testnet.binancefuture.com
        client.FUTURES_URL = 'https://testnet.binancefuture.com'
        
        logger.info("Binance Client initialized successfully for Testnet.")
        return client
    except Exception as e:
        logger.error(f"Failed to initialize Binance Client: {e}")
        raise
