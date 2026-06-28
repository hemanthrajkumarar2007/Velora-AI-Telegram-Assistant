<p align="center">
  <img src="screenshots/project-banner.png" alt="Velora Banner" width="100%">
</p>

<h1 align="center">🚀 Velora – AI-Powered Telegram Productivity Assistant</h1>

<p align="center">
An intelligent AI assistant built with <strong>n8n</strong>, <strong>Telegram</strong>, <strong>Large Language Models (LLMs)</strong>, and <strong>Google Workspace</strong> to automate productivity through natural conversations, workflow automation, and AI-powered assistance.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Built%20With-n8n-orange" />
  <img src="https://img.shields.io/badge/AI-LLMs-blue" />
  <img src="https://img.shields.io/badge/Telegram-Bot-2CA5E0" />
  <img src="https://img.shields.io/badge/License-MIT-green" />
</p>

---

# 📖 Overview

Velora is an AI-powered Telegram assistant that combines conversational AI with workflow automation to simplify everyday productivity.

The assistant enables users to interact naturally through Telegram using text and voice, manage Google Tasks, access calendars, retrieve emails, and automate routine workflows—all from a single conversational interface.

This project demonstrates practical applications of AI agents, workflow orchestration, API integration, and Large Language Models (LLMs) using the n8n automation platform.

---

# ✨ Features

* 🤖 AI-powered conversational assistant
* 💬 Natural language understanding
* 🎤 Voice and text interaction
* 📅 Google Calendar integration
* ✅ Google Tasks management
* 📧 Gmail integration
* 🧠 Context-aware AI conversations
* ⚡ Intelligent workflow automation
* 🔗 Telegram Bot integration
* 🔄 Modular n8n workflow architecture

---

# 🛠 Technology Stack

| Technology          | Purpose                     |
| ------------------- | --------------------------- |
| n8n                 | Workflow Automation         |
| Telegram Bot API    | User Interaction            |
| OpenRouter          | Large Language Model Access |
| OpenAI              | Speech-to-Text              |
| Google Calendar API | Calendar Management         |
| Google Tasks API    | Task Management             |
| Gmail API           | Email Integration           |
| JSON                | Workflow Configuration      |

---

# 🏗 Architecture

```text
                User
                  │
                  ▼
           Telegram Bot
                  │
                  ▼
           n8n Workflow Engine
                  │
       ┌──────────┼──────────┐
       │          │          │
       ▼          ▼          ▼
 OpenRouter   Google APIs   Memory
    (LLM)   Calendar • Gmail • Tasks
       │
       ▼
 AI Response Generation
       │
       ▼
 Telegram Response
```

---

# 📸 Project Screenshots

## n8n Workflow

![Workflow](screenshots/n8n-workflow.png)

---

## Telegram Conversation

![Telegram Chat](screenshots/telegram-chat.png)

---

## Task Creation

![Task Creation](screenshots/task-creation.png)

---

## Voice Interaction

![Voice Interaction](screenshots/voice-message.png)

---

# 📂 Project Structure

```text
Velora-AI-Telegram-Assistant
│
├── README.md
├── LICENSE
├── .gitignore
│
├── docs
│   ├── architecture.md
│   ├── features.md
│   └── setup.md
│
├── workflow
│   └── velora-workflow.json
│
└── screenshots
    ├── project-banner.png
    ├── n8n-workflow.png
    ├── telegram-chat.png
    ├── task-creation.png
    └── voice-message.png
```

---

# 🚀 Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/hemanthrajkumarar2007/Velora-AI-Telegram-Assistant.git
```

## 2. Import the Workflow

Import `workflow/velora-workflow.json` into your n8n instance.

## 3. Configure Credentials

Set up the required credentials in n8n:

* Telegram Bot API
* OpenRouter API
* OpenAI API (Speech-to-Text)
* Google Calendar OAuth
* Google Tasks OAuth
* Gmail OAuth

## 4. Activate the Workflow

Enable the workflow and start chatting with your Telegram bot.

---

# 💡 Example Use Cases

* Create and manage tasks
* View upcoming calendar events
* Read email summaries
* Interact using voice or text
* Ask general AI questions
* Automate repetitive daily activities

---

# 🎯 Skills Demonstrated

* AI Workflow Automation
* Large Language Models (LLMs)
* Prompt Engineering
* API Integration
* Conversational AI
* AI Agent Development
* n8n Workflow Design
* Google Workspace Integration
* Telegram Bot Development

---

# 🔮 Future Enhancements

* Long-term memory
* Multi-language support
* WhatsApp integration
* Weather updates
* News summarization
* Document analysis
* Personal finance assistant
* Voice response generation

---

# 👨‍💻 Author

**Hemanth Raj**

Aspiring AI & Machine Learning Engineer passionate about building AI agents, workflow automation systems, and intelligent productivity applications.

* GitHub: https://github.com/hemanthrajkumarar2007

---

# 📄 License

This project is licensed under the MIT License.

---

# ⭐ Support

If you found this project interesting, consider giving it a ⭐ on GitHub.
