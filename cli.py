import click
from bot.orders import place_order
from bot.validators import *
from bot.logging_config import setup_logger

setup_logger()

@click.command()
@click.option('--symbol', prompt='Symbol (e.g., BTCUSDT)')
@click.option('--side', prompt='Side (BUY/SELL)')
@click.option('--order_type', prompt='Order Type (MARKET/LIMIT)')
@click.option('--quantity', prompt='Quantity')
@click.option('--price', default=None)

def run(symbol, side, order_type, quantity, price):
    try:
        validate_side(side)
        validate_order_type(order_type)
        validate_quantity(quantity)

        # 👇 FIX: ask price manually
        if order_type == "LIMIT" and not price:
            price = input("Enter Price for LIMIT order: ")

        print("\nOrder Summary:")
        print(symbol, side, order_type, quantity, price)

        result = place_order(symbol, side, order_type, quantity, price)

        print("\nOrder Result:")
        print(result)

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    run()