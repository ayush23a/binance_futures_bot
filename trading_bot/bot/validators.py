class ValidationError(Exception):
    pass

def validate_order_input(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    
    if not symbol or not isinstance(symbol, str):
        raise ValidationError("Symbol must be a non-empty string.")

    if side not in ["BUY", "SELL"]:
        raise ValidationError("Side must be 'BUY' or 'SELL'.")

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValidationError("Type must be 'MARKET' or 'LIMIT'.")

    if quantity <= 0:
        raise ValidationError("Quantity must be greater than 0.")

    if order_type == "LIMIT":
        if price is None:
            raise ValidationError("Price is required for LIMIT orders.")
        if price <= 0:
            raise ValidationError("Price must be greater than 0 for LIMIT orders.")
