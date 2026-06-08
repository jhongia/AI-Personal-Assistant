# Development Guide

## Project Structure

```
jhons-assistant/
├── agent.py              # Core AI agent
├── web_interface.py      # Flask web app
├── telegram_bot.py       # Telegram bot
├── main.py              # Main entry point
├── config.py            # Configuration
├── requirements.txt     # Dependencies
├── README.md            # Documentation
├── .env.example         # Environment variables template
└── docs/
    ├── api.md           # API reference
    ├── development.md   # This file
    └── deployment.md    # Deployment guide
```

## Adding New Tools

To add a new tool to the agent:

1. Create a method in the `CodingAssistant` class
2. Add it to the `self.tools` list in `__init__`
3. Update the configuration in `config.py`

Example:

```python
def new_tool(self, input: str) -> str:
    # Implement your tool logic
    return result

# In __init__:
self.tools.append(Tool(
    name="New Tool",
    func=self.new_tool,
    description="Description of what the tool does"
))
```

## Configuration

Edit `config.py` to customize:

- Model settings (temperature, max tokens)
- Enabled tools
- Web server settings
- API keys (loaded from .env)

## Testing

Run individual components:

```bash
# Activate virtual environment
source .venv/bin/activate

# Test agent directly
python -c "from agent import assistant; print(assistant.chat('Hello'))"

# Test web interface
python web_interface.py

# Test telegram bot
python telegram_bot.py
```

## Best Practices

- Always handle exceptions in tool methods
- Use timeouts for long-running operations
- Validate inputs before processing
- Keep sensitive data in environment variables