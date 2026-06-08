# API Reference

## Agent Class

### `CodingAssistant`

Main class for the AI assistant.

#### Methods

- `chat(message: str) -> str`: Process a user message and return response
- `execute_code(code: str) -> str`: Execute Python code
- `web_search(query: str) -> str`: Search the web
- `read_file(filepath: str) -> str`: Read file contents
- `write_file(input_str: str) -> str`: Write to file
- `run_terminal(command: str) -> str`: Execute terminal command

## Web Interface

### Endpoints

- `GET /`: Main chat interface
- `POST /chat`: Send message and get response

Request body for /chat:
```json
{
  "message": "Your message here"
}
```

Response:
```json
{
  "response": "Assistant's response"
}
```

## Telegram Bot

### Commands

- `/start`: Initialize conversation
- `/help`: Show help message

### Message Handling

Send any text message to interact with the assistant.