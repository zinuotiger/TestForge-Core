# TestForge Core

Website & Code Testing Platform - clean, modular, demo-ready.

## Features

| Feature | Description |
|---|---|
| Website Test | Crawl + auto-test any website |
| Code Test | Analyze + generate + execute code tests |
| Token Usage | Track LLM token consumption |
| Settings | Configure SMTP, LLM, and app settings |

## Quick Start

```bash
# Backend
pip install -r requirements.txt
uvicorn backend.main:app --reload --port 9876

# Frontend
cd frontend
npm install
npm run dev
```

Open http://localhost:9876

Default login: admin / admin

## Project Structure

```
TestForge-Core/
├── backend/
│   ├── api/          # REST API routes
│   ├── core/         # Testing engines (web crawler, auto tester, token tracker)
│   ├── generator/    # Test generators (OpenAPI parser, API test generator)
│   ├── executors/    # Test executors (HTTP, code)
│   ├── safety/       # Auth, rate limiting, exception handling
│   ├── models/       # Data models + SQLite/PostgreSQL store
│   ├── reporter/     # PDF report generator
│   ├── dsl/          # Test DSL
│   ├── config.py     # Centralized settings
│   └── main.py       # FastAPI application entry
├── frontend/
│   └── src/
│       └── pages/    # WebsiteTester, CodeTester, TokenUsage, Settings
└── requirements.txt
```
