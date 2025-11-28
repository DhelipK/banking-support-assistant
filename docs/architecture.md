# System Architecture – Banking Support Assistant

This document describes the high-level architecture of the system.

---

## 🏗️ Overview

The system is structured as a cloud-hosted, multi-agent GenAI backend with a separate frontend and strong separation of concerns.

---

## 🧱 Components

### **1. Frontend (Next.js)**
- Ticket list & detail pages  
- SLA status indicators  
- AI suggestions panel  
- Authentication via Cognito  
- Deployed using AWS S3 + CloudFront  

### **2. Backend (FastAPI + LangGraph)**
- REST API for tickets and AI actions  
- Multi-agent workflow engine (Intake, Routing, Assistant, SLA, Escalation)  
- Business logic layer  
- Audit log writer  
- Hosted on **AWS ECS Fargate**  

### **3. Database (PostgreSQL – AWS RDS)**
Stores:
- Tickets  
- SLA policies  
- AI decisions  
- Audit logs  
- User feedback  

### **4. LLM Provider (OpenAI GPT)**
Used for:
- Classification  
- Summarization  
- Explanation  
- Escalation summaries  
No RAG, no fine-tuning.

### **5. Scheduler (AWS EventBridge + Lambda)**
- Triggers SLA Triage Agent periodically  
- Performs SLA checks  
- Writes SLA alerts into DB  

---

## 🛡️ Security & Compliance

- Cognito authentication  
- Role-based access  
- HITL enforced through backend  
- Audit log for every AI output  
- No direct write operations from AI  

---

## 🌐 High-Level Data Flow

1. User creates a ticket  
2. Backend triggers **Intake Agent**  
3. AI suggests classification + summary + SLA  
4. User reviews and approves  
5. Routing Agent suggests the correct queue  
6. Assistant Agent provides ongoing help  
7. SLA Agent checks deadlines via scheduler  
8. Escalation Agent creates summaries when needed  
9. All actions logged in DB for audit  

