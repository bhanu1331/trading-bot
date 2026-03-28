from bot.client import get_client
import logging

client = get_client()

def place_order(symbol, side, order_type, quantity, price=None):
    try:
        # ✅ Log request
        logging.info(f"Placing Order: symbol={symbol}, side={side}, type={order_type}, quantity={quantity}, price={price}")

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        # ✅ Log response
        logging.info(f"Order Response: {order}")

        return order

    except Exception as e:
        # ✅ Log error
        logging.error(f"Error placing order: {str(e)}")
        return {"error": str(e)}