# Magicpin Vera AI Assistant

An AI-powered conversational assistant built for the Magicpin Vera Backend Challenge.

The assistant uses Google Gemini along with merchant, customer, category, trigger, and conversation contexts to generate intelligent and context-aware responses.

---

# Features

- Context-aware conversations
- Versioned context storage
- Conversation memory
- Google Gemini integration
- Trigger-based proactive messaging
- Automatic handling of:
  - Merchant opt-outs
  - Auto replies
- FastAPI REST API
- Swagger documentation

---

# Tech Stack

- Python 3.11+
- FastAPI
- Google Gemini API
- Pydantic
- Uvicorn
- Python Dotenv

---

# Project Structure

```
app/
│
├── api/
│   ├── context.py
│   ├── health.py
│   ├── metadata.py
│   ├── tick.py
│   └── reply.py
│
├── models/
│   └── schemas.py
│
├── services/
│   ├── ai_service.py
│   ├── context_store.py
│   ├── conversation_store.py
│   ├── logger.py
│   └── prompt_builder.py
│
├── config.py
├── constants.py
└── main.py

requirements.txt
.env.example
README.md
```

---

# Installation

Clone the repository

```bash
git clone <repository-url>

cd <repository-folder>
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

Example:

```env
TEAM_NAME=Team Name
TEAM_MEMBER=Your Name
CONTACT_EMAIL=example@gmail.com

MODEL=gemini-2.5-flash
APPROACH=Context-aware AI Assistant
VERSION=1.0.0

GEMINI_API_KEY=YOUR_API_KEY
```

---

# Run the Server

```bash
uvicorn app.main:app --reload
```

Server

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

# API Endpoints

## GET /v1/healthz

Returns server health and loaded context counts.

---

## GET /v1/metadata

Returns team and model information.

---

## POST /v1/context

Stores merchant, customer, category, and trigger contexts.

Supports version control to reject stale updates.

---

## POST /v1/tick

Processes available triggers and generates proactive outreach actions.

---

## POST /v1/reply

Generates AI responses based on:

- Merchant Context
- Customer Context
- Category Context
- Trigger Context
- Conversation History

Also supports:

- Auto reply detection
- Merchant opt-out detection
- Multi-turn conversations

---

# Architecture

```
Judge Simulator
        │
        ▼
     FastAPI API
        │
        ├───────────────┐
        ▼               ▼
 Context Store   Conversation Store
        │               │
        └──────┬────────┘
               ▼
        Prompt Builder
               ▼
         Google Gemini
               ▼
        AI Response
```

---

# AI Approach

The assistant follows these steps:

1. Receive context updates.
2. Store contexts using version control.
3. Maintain conversation history.
4. Build a structured prompt.
5. Send the prompt to Gemini.
6. Return a concise, context-aware response.

---

# Assumptions

- Context IDs are unique.
- Latest version always replaces older versions.
- Conversation history is stored in memory.
- Trigger information is optional during replies.

---

# Future Improvements

- Persistent database storage
- Redis conversation cache
- Better replay handling
- Smarter auto-reply detection
- Analytics dashboard

---

