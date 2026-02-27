from typing import Optional


def validate_symbol(symbol: str) -> str:
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT (e.g., BTCUSDT)")
    return symbol.upper()


def validate_side(side: str) -> str:
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    return side


def validate_order_type(order_type: str) -> str:
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")
    return order_type


def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")
    return quantity


def validate_price(order_type: str, price: Optional[float]) -> Optional[float]:
    if order_type == "LIMIT" and price is None:
        raise ValueError("LIMIT orders require price")
    if price is not None and price <= 0:
        raise ValueError("Price must be greater than 0")
    return price