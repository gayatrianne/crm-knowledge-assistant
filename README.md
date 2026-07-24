# Project Name: AskTeena

## What this is
This Proof of Concept (POC) explores how a Retrieval-Augmented Generation (RAG) AI chatbot can streamline CRM interactions. Instead of navigating multiple CRM screens to find account details, orders, contacts, and recent communications, a sales agent can ask questions in plain English and receive relevant information through a conversational interface.

Objective: Validate whether an AI-driven approach can simplify information retrieval and improve the user experience before committing to a full-scale enterprise implementation.

## Why I'm building this
Having spent 18 years working with enterprise CRM systems, I've seen firsthand how much time agents spend navigating multiple screens to piece together customer information.

This project combines my enterprise CRM experience with modern Generative AI capabilities. The goal is to explore a practical, low-cost approach to reducing agent friction, minimizing cognitive load, and evaluating whether AI can transform complex CRM navigation into a simple conversational experience.

## Current scope (Phase 1)
As this is a Proof of Concept (POC), the implementation is intentionally streamlined, with all technical components running locally and the overall architecture kept to a minimum. The primary objective is to validate the end-to-end AI workflow rather than build a production-ready enterprise solution.

Current Capabilities:

- **Target Data**: The scope is strictly limited to customer account information.
- **Input**: The AI chatbot accepts natural language queries from sales agents (e.g., searching by customer name or customer ID).
- **Processing & Output**: It searches a local data source for matching customer records and returns relevant account summaries through a conversational interface.

## Planned future phases
- **Phase 2**: customer-facing chatbot with identity verification before disclosing account info
- **Phase 3**: deploy on Azure using AI Search + Azure OpenAI

## Tech stack
| Component       | Technology                           |
| --------------- | ------------------------------------ |
| Language        | Python                               |
| Web Framework   | Flask                                |
| Vector Database | ChromaDB                             |
| LLM             | Anthropic Claude                     |
| Data Source     | Local CSV                            |
| AI Pattern      | Retrieval-Augmented Generation (RAG) |


### Key Design Decision: Vendor Abstraction

To ensure long-term flexibility, the LLM integration is completely decoupled from the application layer behind a dedicated abstraction module.

```
[Application Layer] ──> [LLM Abstraction Module] ──> [Current LLM Provider]
                                                      │ (Swappable)
                                                      └──> [Future LLM Provider]
```

- **Vendor Agility**: If the project transitions to a different LLM provider or an open-source, local model in the future, modifications are strictly isolated to this module.
- **Architectural Stability**: The core business logic remains entirely unchanged, preventing a costly, large-scale re-architecture down the road.

## Architecture Diagram

```
Sales Agent
      │
      ▼
 Flask Web UI
      │
      ▼
Application Layer
      │
      ▼
LLM Abstraction Layer
      │
      ├────────► Anthropic Claude
      │
      ▼
ChromaDB
      ▲
      │
Customer Account Data (CSV)
```

## Key Learning Outcomes
- Enterprise RAG architecture
- Prompt engineering
- Embedding generation
- Vector search using ChromaDB
- LLM abstraction for vendor independence
- Flask-based conversational UI

## Status
06-July-2026:
The end-to-end RAG pipeline is fully functional. Sales agents can query customer account data through a browser-based chat interface using plain English and receive context-aware responses powered by Claude AI.

Next: Formal project initiation to expand the scope beyond customer accounts to include Contacts, Opportunities, and Service Cases, followed by deployment on Azure using a production-ready architecture.

## How to Run

1. Clone the repository
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
4. Install dependencies: `pip install -r requirements.txt`
5. Add your Anthropic API key to a `.env` file: `ANTHROPIC_API_KEY=your-key-here`
6. Run the data ingestion: `python src/ingest.py`
7. Start the app: `python src/app.py`
8. Open browser at: `http://127.0.0.1:5000`

## Author
**Gayatri Anne**
Lead Domain Architect | 18+ years Enterprise CRM & IT Architecture
Azure Certified: AZ-900 | AZ-104 | AZ-305 | AI-900 | AI-102
TOGAF Foundation Certified
