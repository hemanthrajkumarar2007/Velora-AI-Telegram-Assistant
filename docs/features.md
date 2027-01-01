# Velora AI — Verified Features

Every feature listed below maps directly to active nodes inside [`workflow/velora-workflow.json`](../workflow/velora-workflow.json).

## 1. Input Channels
- **Telegram Trigger (`Listen for incoming events`):** Captures incoming text messages and voice notes from the configured Telegram bot.
- **Voice or Text Routing (`If` + `Voice or Text`):** Branches audio attachments through Telegram file download (`Get Voice File`) before transcription, while passing text straight to the agent.

## 2. Speech & Reasoning
- **Speech-to-Text (`Transcribe a recording`):** Uses the OpenAI transcription node (`@n8n/n8n-nodes-langchain.openAi`) to convert voice recordings into text prompts.
- **LLM Reasoning (`OpenRouter`):** Routes chat completion calls through `@n8n/n8n-nodes-langchain.lmChatOpenRouter`.
- **Conversational Memory (`Window Buffer Memory`):** Retains recent message turns via `@n8n/n8n-nodes-langchain.memoryBufferWindow` so follow-up commands preserve context.
- **Agent Orchestrator (`Jackie, AI Assistant`):** Uses `@n8n/n8n-nodes-langchain.agent` to decide when to answer directly or invoke Google Workspace tools.

## 3. Google Workspace Tools
- **Google Calendar (`Google Calendar`):** Manages and queries calendar events via OAuth 2.0.
- **Google Tasks (`Create a task in Google Tasks`, `Get many tasks in Google Tasks`):** Creates new tasks and lists existing tasks from natural-language prompts.
- **Gmail (`Get Email`, `Send Email`):** Reads recent messages and sends emails using Gmail OAuth 2.0 tool nodes.

## 4. Output Delivery
- **Telegram Reply (`Telegram`):** Sends the agent's final natural-language reply back to the originating chat.
