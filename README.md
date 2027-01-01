<div align="center">
  <img src="docs/banner.svg" width="100%" alt="Velora AI — Telegram Productivity Assistant" />
</div>

<p align="center">
  <a href="#overview"><strong>Overview</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="#architecture"><strong>Architecture</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="#screenshots"><strong>Screenshots</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="docs/Setup.md"><strong>Setup Guide</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="#verification"><strong>Testing</strong></a>
</p>

---

## Overview

**Velora AI** is a voice- and text-enabled Telegram productivity assistant orchestrated with **n8n**. It unifies conversational LLM reasoning with **Google Calendar**, **Google Tasks**, and **Gmail** inside one chat interface, enabling users to capture tasks, check schedules, read or send emails, and transcribe voice notes without switching apps.

## Problem Statement

Managing personal schedules, tasks, and email across separate mobile apps introduces friction—especially for quick voice notes captured on the move. Most standalone chatbots answer questions but cannot act directly on a user's workspace tools.

## Solution

A modular **24-node n8n LangChain workflow** (`16` functional nodes + `8` inline documentation notes) connects a Telegram bot trigger, OpenAI speech-to-text transcription, windowed conversation memory, an OpenRouter-backed LLM agent, and OAuth-scoped Google Workspace tools.

---

## Key Features

- **Voice & Text Input Routing:** Branches incoming Telegram voice recordings through OpenAI Speech-to-Text while passing text directly to the agent.
- **LLM Reasoning via OpenRouter:** Uses `@n8n/n8n-nodes-langchain.lmChatOpenRouter` paired with `Window Buffer Memory` for multi-turn context.
- **Google Calendar Integration:** Queries and manages calendar events from natural-language prompts.
- **Google Tasks Management:** Creates new tasks and retrieves existing task lists (`Create a task`, `Get many tasks`).
- **Gmail Automation:** Reads recent emails and dispatches outgoing messages via Gmail OAuth tool nodes.
- **Secret-Free Export:** Stores zero API keys or tokens inside `workflow/velora-workflow.json`.

See [docs/features.md](docs/features.md) for the exact node-by-node mapping.

---

## Technology Stack

| Layer | Technology |
| :--- | :--- |
| **Orchestration** | n8n (`workflow/velora-workflow.json`, 24 nodes) |
| **Agent & Memory** | `@n8n/n8n-nodes-langchain.agent`, `memoryBufferWindow` |
| **LLM & Speech** | OpenRouter Chat Model, OpenAI Speech-to-Text |
| **Messaging** | Telegram Bot API |
| **Workspace APIs** | Google Calendar, Google Tasks, Gmail (OAuth 2.0) |
| **Validation** | Python `unittest` schema & secret-hygiene suite |

---

## Architecture

```mermaid
flowchart TD
    U["User (Text or Voice)"] --> TG["Telegram Trigger"]
    TG --> IF{"Audio Attachment?"}
    IF -- "Yes" --> DL["Get Voice File"] --> STT["OpenAI Speech-to-Text"] --> SET["Voice or Text"]
    IF -- "No" --> SET
    SET --> AGENT["LangChain AI Agent"]
    MEM["Window Buffer Memory"] -.-> AGENT
    LLM["OpenRouter LLM"] -.-> AGENT
    GCAL["Google Calendar"] -.-> AGENT
    GTASK["Google Tasks"] -.-> AGENT
    GMAIL["Gmail"] -.-> AGENT
    AGENT --> OUT["Telegram Reply"] --> U
```

Detailed diagram & notes: [docs/architecture.md](docs/architecture.md).

---

## Screenshots

### Modular n8n Workflow
![Velora AI n8n Workflow](screenshots/n8n-workflow.png)

### Telegram Conversation
![Velora AI Telegram Chat](screenshots/telegram-chat.png)

### Automated Task Creation
![Velora AI Task Creation](screenshots/task-creation.png)

---

## Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/hemanthrajkumarar2007/Velora-AI-Telegram-Assistant.git
   cd Velora-AI-Telegram-Assistant
   ```
2. **Import the workflow** into your n8n instance: `workflow/velora-workflow.json`.
3. **Configure credentials inside n8n** (Telegram Bot API, OpenRouter, OpenAI, and Google OAuth for Calendar, Tasks, and Gmail). See [docs/Setup.md](docs/Setup.md) and [`.env.example`](.env.example).
4. **Activate** the workflow and message your bot on Telegram.

> **Security Note:** `.env` is ignored via `.gitignore`. Never commit live tokens, OAuth client secrets, or personal webhook URLs.

---

## Verification

Run the automated workflow integrity and secret-hygiene checks:

```bash
python -m unittest discover -s tests -v
```

Validates: JSON schema, all 9 required integration node types, unique non-empty node names, connection graph referential integrity, and zero hardcoded API keys/tokens.

---

## Project Structure

```text
Velora-AI-Telegram-Assistant/
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
├── docs/
│   ├── banner.svg
│   ├── architecture.md
│   ├── features.md
│   └── Setup.md
├── screenshots/
│   ├── n8n-workflow.png
│   ├── project-banner.png
│   ├── task-creation.png
│   └── telegram-chat.png
├── tests/
│   └── test_workflow.py
└── workflow/
    └── velora-workflow.json
```

---

## Future Improvements

- Persistent long-term memory backed by a database instead of session buffer memory
- Voice reply synthesis (TTS) for hands-free mobile responses
- Scheduled morning briefing digest across Calendar, Tasks, and unread Gmail threads

---

## Author & Contact

**Hemanth Rajkumar A R** — B.Tech AI & ML, NMIT Bengaluru  
[GitHub](https://github.com/hemanthrajkumarar2007) &nbsp;&middot;&nbsp; [Portfolio](https://hemanth-rajkumar.vercel.app/) &nbsp;&middot;&nbsp; [LinkedIn](https://linkedin.com/in/hemanth-rajkumar) &nbsp;&middot;&nbsp; [Email](mailto:hemanthrajkumarar2007@gmail.com)

Licensed under the [MIT License](LICENSE).
