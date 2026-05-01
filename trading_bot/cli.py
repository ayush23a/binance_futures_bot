import argparse
import sys
from bot.client import get_binance_client
from bot.orders import place_order
from bot.validators import validate_order_input, ValidationError
from bot.logging_config import logger

def print_summary(args):
    print("--- ORDER REQUEST SUMMARY ---")
    print(f"Symbol:   {args.symbol}")
    print(f"Side:     {args.side}")
    print(f"Type:     {args.type}")
    print(f"Quantity: {args.quantity}")
    if args.type == 'LIMIT':
        print(f"Price:    {args.price}")
    if args.type == 'STOP_MARKET':
        print(f"Stop Px:  {args.stop_price}")
    print("-----------------------------\n")

def print_response(response):
    print("--- ORDER RESPONSE ---")
    order_id = response.get('orderId') or response.get('algoId')
    status = response.get('status') or response.get('algoStatus') or 'NEW'
    print(f"Order ID:      {order_id}")
    print(f"Status:        {status}")
    print(f"Executed Qty:  {response.get('executedQty', '0.0')}")
    avg_price = response.get('avgPrice', 'N/A')
    
    if avg_price == '0.00000' and response.get('price') != '0':
         avg_price = response.get('price') # limit order price requested
    print(f"Avg Price:     {avg_price}")
    print("----------------------\n")

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", type=str, required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, required=True, choices=["BUY", "SELL"], help="Order side: BUY or SELL")
    parser.add_argument("--type", type=str, required=True, choices=["MARKET", "LIMIT", "STOP_MARKET"], help="Order type: MARKET, LIMIT, or STOP_MARKET")
    parser.add_argument("--quantity", type=float, required=True, help="Quantity to trade")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT orders)")
    parser.add_argument("--stop-price", type=float, help="Stop Price (required for STOP_MARKET orders)")

    args = parser.parse_args()
    args.symbol = args.symbol.upper()
    args.side = args.side.upper()
    args.type = args.type.upper()

    try:
        validate_order_input(args.symbol, args.side, args.type, args.quantity, args.price, args.stop_price)
        print_summary(args)

        # Initialize Client
        client = get_binance_client()

        # Place Order
        print("Sending order to Binance Futures Testnet...")
        response = place_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price
        )

        print_response(response)
        print("Success: Order placed successfully.")

    except ValidationError as e:
        logger.error(f"Validation Error: {e}")
        print(f"Validation Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: An error occurred. Check logs for details. {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
