# Persona Adaptive Customer Support Agent

## Overview

AI-powered support assistant that:

- Detects customer personas
- Uses RAG for grounded answers
- Adapts responses
- Escalates unresolved issues

## Personas

1. Technical Expert
2. Frustrated User
3. Business Executive

## Architecture

User Query
↓
Persona Detection
↓
Vector Search (ChromaDB)
↓
Adaptive Response Generation
↓
Escalation Check
↓
Human Handoff

## Tech Stack

- Python
- Gemini 2.5 Flash
- ChromaDB
- Sentence Transformers
- Streamlit

## Setup

pip install -r requirements.txt

Create .env

GEMINI_API_KEY=xxxx

python ingest.py

streamlit run app.py