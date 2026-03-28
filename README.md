# Binance Futures Trading Bot

## Overview
This project is a simplified trading bot built in Python that interacts with the Binance Futures Testnet (USDT-M). It allows users to place MARKET and LIMIT orders via a command-line interface (CLI) with proper validation, logging, and error handling.

## Features
- Place MARKET and LIMIT orders
- Supports both BUY and SELL operations
- CLI-based user input
- Structured modular code
- Input validation and error handling
- Logging of API requests, responses, and errors

## Setup Instructions

1. Clone the repository
git clone <your-repo-link>
cd trading_bot

2. Install dependencies
pip install -r requirements.txt

3. Create a .env file in the project root and add:
API_KEY=your_api_key
API_SECRET=your_secret_key

## How to Run

python cli.py

## Example Usage

MARKET Order
Symbol: BTCUSDT
Side: BUY
Order Type: MARKET
Quantity: 0.002

LIMIT Order
Symbol: BTCUSDT
Side: SELL
Order Type: LIMIT
Quantity: 0.002
Price: 67000

## Logs

All API interactions are logged in:
trading_bot.log

This includes:
- Order request details
- Order response details
- Error messages (if any)

## Project Structure

trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
├── trading_bot.log

## Assumptions
- Binance Futures Testnet account is active
- API keys are valid and configured correctly
- Internet connection is available

## Important Note
Do NOT upload your .env file or API keys to GitHub.