# 🤖 Persona-Adaptive Customer Support Agent

## Overview

The Persona-Adaptive Customer Support Agent is an AI-powered support assistant that dynamically adapts its responses based on the customer's detected persona. The system combines Persona Detection, Retrieval-Augmented Generation (RAG), ChromaDB Vector Search, and Large Language Models (LLMs) to provide personalized, context-aware support experiences.

The application is designed to improve customer satisfaction by tailoring communication styles for different user types while ensuring factual accuracy through document-grounded responses.

---

## Problem Statement

Traditional customer support systems provide generic responses regardless of the user's communication style or expertise level.

This often leads to:

* Poor customer experience
* Increased support escalations
* Miscommunication between users and support teams
* Longer resolution times

This project addresses these challenges by automatically identifying user personas and generating personalized responses grounded in organizational knowledge documents.

---

## Key Features

### Persona Detection

Automatically classifies users into one of the following personas:

* Technical Expert
* Frustrated User
* Business Executive

### Retrieval-Augmented Generation (RAG)

Retrieves relevant information from the organization's knowledge base before generating responses.

### Adaptive Response Generation

Adjusts tone, detail level, and communication style according to the detected persona.

### Human Escalation Workflow

Escalates critical or low-confidence cases to human support agents.

### Knowledge Base Search

Uses semantic vector search for accurate information retrieval.

### Conversation History Tracking

Maintains user interaction history during the session.

---

## System Architecture

```text
User Query
     │
     ▼
Persona Classifier
     │
     ▼
Knowledge Retrieval (ChromaDB)
     │
     ▼
Context Selection
     │
     ▼
Response Generator
     │
     ▼
Confidence Evaluation
     │
     ├── High Confidence → AI Response
     │
     └── Low Confidence → Human Escalation
```

---

## Technology Stack

### Frontend

* Streamlit

### Backend

* Python

### Retrieval Layer

* ChromaDB
* Sentence Transformers

### Embedding Model

* all-MiniLM-L6-v2

### LLM

* Google Gemini 2.5 Flash

### Document Processing

* LangChain Text Splitters
* PyPDF

### Environment Management

* Python Virtual Environment
* python-dotenv

---

## Project Structure

```text
persona-support-agent/
│
├── data/
│   ├── account_lockout.md
│   ├── api_authentication.md
│   ├── billing_policy.md
│   ├── faq.md
│   ├── payment_failures.md
│   ├── subscription_management.md
│   ├── troubleshooting_network.md
│   ├── user_roles_permissions.md
│   ├── webhook_setup.md
│   └── password_reset_guide.pdf
│
├── src/
│   ├── classifier.py
│   ├── rag_pipeline.py
│   ├── generator.py
│   ├── escalator.py
│   ├── handoff.py
│   ├── prompts.py
│   └── config.py
│
├── chroma_db/
├── app.py
├── ingest.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

## Installation Guide

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/persona-support-agent.git

cd persona-support-agent
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Knowledge Base Ingestion

Before running the application, build the vector database.

```bash
python ingest.py
```

Expected Output:

```text
Indexed: account_lockout.md
Indexed: api_authentication.md
Indexed: billing_policy.md
...

Knowledge Base Indexed Successfully
```

---

## Running the Application

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

---

## Example Queries

### Technical Expert

```text
Why does my API return 401 Unauthorized?
```

### Frustrated User

```text
I've reset my password 5 times and nothing works!
```

### Business Executive

```text
How will a subscription downgrade affect our quarterly revenue?
```

### Escalation Scenario

```text
I want a refund immediately.
```

---

## Human Escalation Workflow

The system automatically escalates support tickets when:

* Retrieval confidence falls below threshold
* Sensitive issues are detected
* Refund or legal-related requests occur
* Knowledge base lacks sufficient information

Example escalation summary:

```json
{
  "persona": "Frustrated User",
  "issue": "I want a refund immediately",
  "documents_used": [
    "billing_policy.md"
  ],
  "recommended_action": "Human review required"
}
```

---

## Future Enhancements

* Multi-turn conversational memory
* Voice-based support interactions
* Customer sentiment trend analytics
* CRM integration
* Ticketing system integration
* Hybrid search (BM25 + Vector Search)
* Multi-language support
* Feedback learning loop

---

## Business Impact

This solution can help organizations:

* Improve customer satisfaction
* Reduce support resolution time
* Lower support operational costs
* Increase first-contact resolution rates
* Improve support agent productivity

---

## Author

B. S. P. Vignesh

Computer Science Student | AI & GenAI Enthusiast

### Skills

* Python
* Generative AI
* Retrieval-Augmented Generation (RAG)
* ChromaDB
* LangChain
* Streamlit
* Machine Learning
* Full-Stack Development

---

## License

This project is intended for educational, research, and portfolio demonstration purposes.
