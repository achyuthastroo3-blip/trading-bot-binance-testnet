import logging

logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
import logging
import logging_config

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logging.info(
            f"Placing order | Symbol={symbol}, Side={side}, "
            f"Type={order_type}, Qty={quantity}, Price={price}"
        )

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        else:
            raise ValueError("Invalid order type")

        logging.info(f"Order response: {order}")
        return order

    except Exception as e:
        logging.error(f"Order failed: {str(e)}")
        raise
