# 🏦 Banking Support Assistant (Agentic GenAI System)

This project is an enterprise-grade agentic AI application designed for banking ticket workflows.

The system uses **LangGraph**, **FastAPI**, **OpenAI GPT**, and **PostgreSQL** to assist with:

- Ticket classification  
- Summarization  
- Routing suggestions  
- SLA monitoring  
- Escalation summaries  

All actions are **Human-in-the-Loop (HITL)** — the AI never closes or resolves tickets autonomously.

---

## 📁 Project Structure

```text
backend/    → FastAPI + LangGraph backend  
frontend/   → Next.js frontend  
docs/       → Architecture, design notes, user guides  
infra/      → AWS deployment files (ECS, Lambda, EventBridge, etc.)  
```

---

## 📌 Status

The project is currently in the **initialization phase**.

Completed:
- Repository created  
- Top-level folder structure added  

Upcoming:
- Backend setup  
- LangGraph agent workflows  
- Frontend UI  
- AWS deployment configuration  

---

## 📚 Documentation

All design and architecture documentation will be stored in:

```text
docs/
```

This will include:
- System architecture  
- Agent workflows  
- SLA design  
- Data models  
- API specifications  
- User manual  
- Developer technical guide  
