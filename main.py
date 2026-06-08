#!/usr/bin/env python3
"""
Main entry point for Jhon's Assistant
Run all components: web interface and telegram bot
"""

import threading
import time
import subprocess
import sys
import os

def run_web_interface():
    """Run the web interface in a separate process"""
    print("Starting web interface...")
    try:
        process = subprocess.Popen([sys.executable, 'web_interface.py'])
        return process
    except Exception as e:
        print(f"Failed to start web interface: {e}")
        return None

def run_telegram_bot():
    """Run the telegram bot in a separate process"""
    print("Starting telegram bot...")
    try:
        process = subprocess.Popen([sys.executable, 'telegram_bot.py'])
        return process
    except Exception as e:
        print(f"Failed to start telegram bot: {e}")
        return None

if __name__ == '__main__':
    print("Starting Jhon's Assistant...")
    
    # Check if .env exists
    if not os.path.exists('.env'):
        print("Warning: .env file not found. Please create it with your API keys.")
    
    # Start web interface
    web_process = run_web_interface()
    
    # Start telegram bot
    bot_process = run_telegram_bot()
    
    # Keep main thread alive and monitor processes
    try:
        while True:
            time.sleep(1)
            if web_process and web_process.poll() is not None:
                print("Web interface stopped")
            if bot_process and bot_process.poll() is not None:
                print("Telegram bot stopped")
    except KeyboardInterrupt:
        print("Shutting down...")
        if web_process:
            web_process.terminate()
        if bot_process:
            bot_process.terminate()