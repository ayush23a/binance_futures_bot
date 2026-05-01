# Binance Futures Testnet Trading Bot

A Python CLI application for placing orders on the Binance Futures Testnet (USDT-M).

## Features

- Place Market and Limit orders on Binance Futures Testnet.
- Support for BUY and SELL sides.
- Input validation for symbol, side, order type, quantity, and price.
- Structured code with a separate client/API layer and CLI layer.
- Logging of API requests, responses, and errors to `logs/app.log`.
- Exception handling for invalid input, API errors, and network failures.

## Setup Steps

1. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure API Credentials:
   Copy `.env.example` to `.env` and fill in your keys:
   ```bash
   cp .env.example .env
   ```
   
   Inside `.env`:
   ```env
   BINANCE_API_KEY=your_api_key
   BINANCE_API_SECRET=your_api_secret
   ```

## How to Run & Examples

The entry point for the application is `cli.py`. You can run it with the following arguments:

- `--symbol`: Trading symbol (e.g., BTCUSDT)
- `--side`: BUY or SELL
- `--type`: MARKET, LIMIT, or STOP_MARKET
- `--quantity`: Quantity to trade (e.g., 0.001)
- `--price`: Price for LIMIT orders (required if type is LIMIT)
- `--stop-price`: Stop price for STOP_MARKET orders (required if type is STOP_MARKET)

### Example 1: Market Order
Place a Market order to BUY 0.001 BTCUSDT:
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Example 2: Limit Order
Place a Limit order to SELL 0.001 BTCUSDT at 100000 USDT:
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

### Example 3: Stop Market Order
Place a Stop Market order to SELL 0.001 BTCUSDT if the price drops to 90000 USDT:
```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.001 --stop-price 90000
```

## Logs

Execution details, requests, responses, and any errors are logged to `logs/app.log`.

## Assumptions
- The bot interacts strictly with the Binance Futures Testnet.
- The default `timeInForce` for LIMIT orders is set to `GTC` (Good Till Cancelled).
