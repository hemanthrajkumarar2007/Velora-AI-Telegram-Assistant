# Velora AI — Setup & Deployment Guide

Follow these steps to import and run the workflow on your own n8n instance without committing any secrets to Git.

## Prerequisites
- Self-hosted or cloud **n8n** instance (`>= 1.x` with LangChain agent nodes enabled)
- A Telegram bot token created via `@BotFather`
- API credentials for **OpenRouter** (LLM inference) and **OpenAI** (voice transcription)
- A Google Cloud project with **Google Calendar API**, **Google Tasks API**, and **Gmail API** enabled (OAuth 2.0 client)

## 1. Clone the Repository
```bash
git clone https://github.com/hemanthrajkumarar2007/Velora-AI-Telegram-Assistant.git
cd Velora-AI-Telegram-Assistant
```

## 2. Validate the Workflow Export Locally (Optional)
```bash
python -m unittest discover -s tests -v
```

## 3. Configure Environment Variables (Self-Hosted n8n)
Copy `.env.example` to `.env` (already ignored by `.gitignore`) and fill in your local n8n host/encryption settings:
```bash
cp .env.example .env
```

## 4. Import into n8n
1. Open your n8n dashboard → **Workflows** → **Import from File**.
2. Select `workflow/velora-workflow.json`.
3. Re-bind each credential slot inside n8n (exported JSON stores only credential slot names, never secret values):
   - **Telegram API** (`Listen for incoming events`, `Get Voice File`, `Telegram`)
   - **OpenRouter API** (`OpenRouter`)
   - **OpenAI API** (`Transcribe a recording`)
   - **Google Calendar OAuth2 API** (`Google Calendar`)
   - **Google Tasks OAuth2 API** (`Create a task in Google Tasks`, `Get many tasks in Google Tasks`)
   - **Gmail OAuth2 API** (`Get Email`, `Send Email`)

## 5. Activate & Test
1. Toggle the workflow **Active** in n8n.
2. Send a text message (e.g., *"List my tasks for today"*) or a voice note to your Telegram bot.
3. Confirm the reply appears in Telegram and inspect execution traces inside n8n **Executions**.
