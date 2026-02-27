from typing import Optional
from bot.client import BinanceClient
from binance.exceptions import BinanceAPIException, BinanceOrderException


class OrderService:
    def __init__(self):
        self.client = BinanceClient()

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
    ) -> dict:

        try:
            if order_type == "MARKET":
                response = self.client.place_market_order(
                    symbol=symbol,
                    side=side,
                    quantity=quantity
                )

            elif order_type == "LIMIT":
                response = self.client.place_limit_order(
                    symbol=symbol,
                    side=side,
                    quantity=quantity,
                    price=price
                )

            else:
                raise ValueError("Unsupported order type")

            return response

        except BinanceAPIException as e:
            raise Exception(f"Binance API error: {e.message}")

        except BinanceOrderException as e:
            raise Exception(f"Order error: {e.message}")