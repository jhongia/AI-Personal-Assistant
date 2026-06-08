# Jhon's Assistant

A versatile AI assistant that can handle coding, research, and general tasks. Features a web interface for direct interaction and Telegram bot integration for messaging.

## Features

- **AI Agent**: Powered by OpenAI's GPT models with LangChain for tool integration
- **Coding Tasks**: Can execute Python code, analyze code, and assist with development
- **Research**: Web search capabilities for information gathering
- **Web Interface**: Simple chat interface for direct interaction
- **Telegram Bot**: Receive and respond to messages via Telegram

## Setup

### Prerequisites

- Python 3.8+
- OpenAI API key
- Telegram Bot Token (from @BotFather)

### Installation

1. Clone the repository
2. Create a virtual environment and activate it:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file with your API keys:
   ```
   OPENAI_API_KEY=your_openai_key
   TELEGRAM_BOT_TOKEN=your_telegram_token
   ```

### Usage

#### Start All Components

Run everything at once:
```bash
source .venv/bin/activate
python main.py
```

#### Individual Components

**Web Interface:**
```bash
source .venv/bin/activate
python web_interface.py
```
Open http://localhost:8000 in your browser.

**Telegram Bot:**
```bash
source .venv/bin/activate
python telegram_bot.py
```
Send messages to your bot on Telegram.

**Direct Agent:**
```bash
source .venv/bin/activate
python -c "from agent import assistant; print(assistant.chat('Hello'))"
```

## Architecture

- `agent.py`: Core AI agent with tools for coding and research
- `web_interface.py`: Flask web application for chat interface
- `telegram_bot.py`: Telegram bot handler
- `main.py`: Entry point to run all components

## Tools

The agent includes the following tools:
- Code Execution: Run Python code snippets
- Web Search: Search the web for information
- File Operations: Read and write files
- Terminal Commands: Execute shell commands

## Configuration

Edit `config.py` to customize agent behavior, tools, and settings.

## Documentation

- [API Reference](docs/api.md)
- [Development Guide](docs/development.md)
- [Deployment](docs/deployment.md)

## License

MIT License