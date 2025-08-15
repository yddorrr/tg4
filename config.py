"""
Configuration file for the Telegram Crypto Trading Bot
"""

import os
import logging

# Bot Configuration
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
if not BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN environment variable is required")

# Logging Configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# API Keys for future crypto services
COINGECKO_API_KEY = os.getenv("COINGECKO_API_KEY", "")
BINANCE_API_KEY = os.getenv("BINANCE_API_KEY", "")
BINANCE_SECRET_KEY = os.getenv("BINANCE_SECRET_KEY", "")

# Bot Settings
MAX_USERS_PER_ALERT = int(os.getenv("MAX_USERS_PER_ALERT", "1000"))
RATE_LIMIT_MESSAGES = int(os.getenv("RATE_LIMIT_MESSAGES", "20"))
RATE_LIMIT_WINDOW = int(os.getenv("RATE_LIMIT_WINDOW", "60"))

# Trading Settings (for future features)
DEFAULT_SLIPPAGE = float(os.getenv("DEFAULT_SLIPPAGE", "0.5"))
MAX_POSITION_SIZE = float(os.getenv("MAX_POSITION_SIZE", "1000"))
MIN_POSITION_SIZE = float(os.getenv("MIN_POSITION_SIZE", "10"))

# Database Settings (for future features)
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///crypto_bot.db")

# Feature Flags
ENABLE_SNIPER_MODE = os.getenv("ENABLE_SNIPER_MODE", "true").lower() == "true"
ENABLE_PORTFOLIO_TRACKING = os.getenv("ENABLE_PORTFOLIO_TRACKING", "true").lower() == "true"
ENABLE_PRICE_ALERTS = os.getenv("ENABLE_PRICE_ALERTS", "true").lower() == "true"
services:
- type: web
name: telegram-bot
env: python
plan: free
buildCommand: "pip install -r requirements.txt"
startCommand: "python main.py"
envVars:
- key: BOT_TOKEN
sync: false