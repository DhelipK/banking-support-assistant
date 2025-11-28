# Project Scope – Banking Support Assistant

This document defines what the Banking Support Assistant will include and what it will not include.

---

## ✅ In Scope

- Multi-agent workflow using **LangGraph**
- Ticket classification  
- Ticket summarization  
- Suggested routing (domain → category → correct tool/queue)  
- SLA assignment based on policy table  
- SLA monitoring using AWS EventBridge + Lambda  
- Escalation summaries  
- “Ask AI” assistance for agents  
- Full **Human-in-the-Loop (HITL)** approval  
- Audit logging of all AI decisions  
- PostgreSQL-based ticket, SLA, and audit storage  
- Authentication using AWS Cognito  
- Frontend dashboard for:  
  - ticket list  
  - ticket detail view  
  - SLA alerts  
  - AI suggestions

---

## ❌ Out of Scope

- No autonomous ticket closing  
- No RAG or embeddings  
- No fine-tuning or training  
- No integration with real SCB internal systems (mock only)  
- No automation of HR/IT actions — only suggestions  
- No cross-department workflow automation  

---

## 🎯 Project Goal

Provide an enterprise-grade, safe, compliant **agentic AI assistant** for banking support tickets — improving speed and consistency while ensuring human decision-making and full audit traceability.

