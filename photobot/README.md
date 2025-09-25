# Photobot — AI Chatbot Prototype for a Photography Business

Small, learning-focused prototype meant to answer common FAQs and capture leads for a photography studio. 
The goal is to practice applied Python, light NLP/prompting, and clean documentation.

## Features (prototype)
- Answers typical questions (packages, turnaround, privacy).
- Polite lead capture (name, email, event date) for human follow-up.
- Guardrails: if data isn't known (e.g., live availability), the bot hands over to a human.

## Run locally
```bash
# create and activate a virtual environment first (optional but recommended)
# Windows (PowerShell):
#   python -m venv .venv
#   .\.venv\Scripts\Activate
# macOS/Linux (Terminal):
#   python -m venv .venv
#   source .venv/bin/activate

pip install -r requirements.txt
uvicorn app:app --reload
```

Open http://127.0.0.1:8000 to check the health endpoint, and POST to `/chat` with:
```json
{ "message": "hello" }
```

## Structure
```
photobot/
  app.py
  requirements.txt
  prompts/system.txt
  knowledge/faq.json
  tests/conversations.md
  docs/
```

## Roadmap
- Ground answers in a small JSON knowledge base (faq.json).
- Add simple entity extraction for date/email.
- Add a basic lead-capture handover (save to a CSV or email).
- Expand tests and screenshots.