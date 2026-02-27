##### Binance Futures Testnet Trading Bot

# Overview
This is a command-line trading bot built in Python that interacts with Binance Futures Testnet API.

It supports:
• MARKET orders
• LIMIT orders
• Input validation
• Structured logging
• Clean architecture separation


# Architecture

The project follows a layered architecture:
• cli.py → Entry point
• validators.py → Input validation layer
• orders.py → Business logic layer
• client.py → Binance API communication
• logging_config.py → Logging setup

This ensures separation of concerns and maintainability.

# Setup Instructions

1. Install dependencies
pip install -r requirements.txt

2. Create .env file
BINANCE_API_KEY=your_api_key_here
BINANCE_SECRET_KEY=your_secret_key_here

3. Run a MARKET order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

4. Run a LIMIT order
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.002 --price 50000




# Features Implemented
• Argument parsing using argparse
• Input validation layer
• Clean service architecture
• Binance Futures Testnet integration
• Logging system
• Error abstraction layer
• API exception handling

# Log File
All requests, responses, and errors are logged in:
    logs/trading_bot.log