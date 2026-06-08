# AI Personal Assistant 🤖

An AI-powered personal assistant that integrates **OpenAI** with **Telegram** to provide intelligent, conversational automation and task handling.

---

## 🚀 Overview

This project is a lightweight AI assistant that connects a Telegram bot with OpenAI’s language models. It allows users to interact naturally through chat and receive intelligent responses, task support, and automation capabilities.

Designed as a modular and extensible assistant, it can be expanded with additional tools, APIs, and workflows.

---

## ✨ Features

* 💬 Natural language conversations via Telegram
* 🧠 Powered by OpenAI GPT models
* ⚡ Fast and lightweight Python backend
* 🔐 Secure environment-based configuration
* 🧩 Easy to extend with new commands or tools
* 📡 Real-time message handling through Telegram Bot API

---

## 🧱 Tech Stack

* Python 3.10+
* OpenAI API
* Telegram Bot API
* dotenv for environment management

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/jhongia/AI-Personal-Assistant.git
cd AI-Personal-Assistant
```

---

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Setup

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
```

> ⚠️ Never commit your `.env` file to version control.

---

## ▶️ Usage

Start the Telegram bot:

```bash
python main.py
```

Then open Telegram and start chatting with your bot.

---

## 💡 Example Use Cases

* Ask general knowledge questions
* Summarize text or messages
* Brainstorm ideas
* Automate simple conversational tasks
* Extend into task management or personal workflows

---

## 🏗️ Project Structure

```
AI-Personal-Assistant/
│
├── main.py
├── bot/
├── services/
├── utils/
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🔒 Security Best Practices

* Store all secrets in `.env`
* Never expose API keys in code
* Use `.env.example` for templates
* Rotate keys if accidentally exposed

---

## 📈 Roadmap

* [ ] Add memory persistence
* [ ] Support voice messages
* [ ] Add tool / plugin system
* [ ] Multi-user support
* [ ] Web dashboard interface

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

---

## 📄 License

MIT License — feel free to use and modify.

---

## 👤 Author

Built by Jhon Garcia Lecca
Assisted with GitHub Copilot