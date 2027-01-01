# Velora AI — Architecture

The workflow in `workflow/velora-workflow.json` contains **24 nodes** (16 functional nodes + 8 documentation sticky notes) orchestrated inside n8n.

```mermaid
flowchart TD
    U["User (Text or Voice)"] --> TG["Telegram Trigger"]
    TG --> IF{"Audio Attachment?"}
    IF -- "Yes" --> DL["Get Voice File (Telegram)"]
    DL --> STT["Transcribe a Recording (OpenAI STT)"]
    STT --> SET["Voice or Text Normalizer"]
    IF -- "No" --> SET
    SET --> AGENT["LangChain AI Agent"]

    MEM["Window Buffer Memory"] -.-> AGENT
    LLM["OpenRouter Chat Model"] -.-> AGENT
    GCAL["Google Calendar Tool"] -.-> AGENT
    GTASK["Google Tasks Tools (Get / Create)"] -.-> AGENT
    GMAIL["Gmail Tools (Get / Send)"] -.-> AGENT

    AGENT --> OUT["Telegram Reply"]
    OUT --> U
```

## Design Notes
- **Stateless export:** No API keys, OAuth tokens, or webhook secrets are stored in the repository JSON.
- **Modular tool bindings:** Google Calendar, Tasks, and Gmail attach as independent LangChain tools, making it straightforward to disable or extend individual integrations.
- **Short-term context:** `Window Buffer Memory` keeps recent turn context per session inside the active workflow execution memory.
