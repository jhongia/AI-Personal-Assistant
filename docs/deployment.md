# Deployment Guide

## Local Development

1. Create and activate virtual environment: `python -m venv .venv && source .venv/bin/activate`
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your API keys
4. Run `python main.py` to start all components

## Production Deployment

### Web Interface

For production, use a WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 web_interface:app
```

### Telegram Bot

For production bots, consider using webhooks instead of polling:

1. Set up a public URL for your bot
2. Configure `TELEGRAM_WEBHOOK_URL` in `.env`
3. Modify `telegram_bot.py` to use webhooks

### Docker Deployment

Create a `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 5000

CMD ["python", "main.py"]
```

Build and run:

```bash
docker build -t jhons-assistant .
docker run -p 5000:5000 jhons-assistant
```

## Environment Variables

Required:
- `OPENAI_API_KEY`: Your OpenAI API key
- `TELEGRAM_BOT_TOKEN`: Telegram bot token from @BotFather

Optional:
- `TELEGRAM_WEBHOOK_URL`: For webhook-based bot deployment

## Security Considerations

- Never commit `.env` files to version control
- Use HTTPS in production
- Validate and sanitize all inputs
- Limit tool capabilities in production if needed
- Monitor API usage and costs