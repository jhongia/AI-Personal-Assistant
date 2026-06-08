import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

# Agent Configuration
MODEL_NAME = "gpt-4-turbo-preview"
TEMPERATURE = 0.7
MAX_TOKENS = 2000

# Web Interface
WEB_HOST = '0.0.0.0'
WEB_PORT = 8000

# Telegram
TELEGRAM_WEBHOOK_URL = os.getenv('TELEGRAM_WEBHOOK_URL')  # For production

# Tools
ENABLE_CODE_EXECUTION = True
ENABLE_WEB_SEARCH = True
ENABLE_FILE_OPERATIONS = True
ENABLE_TERMINAL = True