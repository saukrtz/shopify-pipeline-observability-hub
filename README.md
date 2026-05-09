# 🚀 Shopify Pipeline Observability Hub: Enterprise Health Dashboard

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B.svg)](https://streamlit.io/)
[![Groq](https://img.shields.io/badge/AI-Groq--Llama3.1-orange.svg)](https://groq.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 📖 Project Overview & Business Problem
In the fast-paced world of E-Commerce, data latency and pipeline failures translate directly to lost revenue. **Shopify Pipeline Observability Hub** is a production-grade monitoring solution designed to provide data engineers and stakeholders with real-time visibility into the health of critical ETL processes.

### The Problem
Traditional data pipelines often operate as "black boxes." When a Sales ETL fails at 3 AM, the business only finds out when the dashboard shows zero sales at 9 AM. This project solves the **"Silent Failure"** problem by providing an automated, AI-driven observability layer that surface issues before they impact business decisions.

---

## 🏗️ End-to-End Architecture
The system follows a **Metadata-Driven Observability Pattern**, decoupling the monitoring layer from the execution layer.

```mermaid
graph TD
    A[Shopify API / Source Systems] -->|ETL Execution| B[Data Pipeline Layer]
    B -->|Log Metadata| C[(metadata.json)]
    C -->|Ingest| D[Pandas Processing Engine]
    E[Groq Llama 3.1 8B] -->|Generate Logic/Alerts| F[AI Orchestrator]
    D --> G[Streamlit Premium UI]
    F --> G
    G -->|User Interaction| H[Data Engineer / Stakeholder]
```

### Key Components:
- **Source Layer:** Simulated Shopify Metadata representing Sales, Inventory, and Customer syncs.
- **AI Layer:** Powered by **Groq Llama 3.1 8B**, used for dynamic anomaly detection and automated dashboard code generation.
- **Visualization Layer:** A high-performance Streamlit application featuring glassmorphism aesthetics and responsive metrics.

---

## 🛠️ Implementation Workflow
1. **Scaffolding:** Initialization of modular project structure and security protocols (`.env`, `.gitignore`).
2. **Data Modeling:** Designing the `metadata.json` schema to track `pipeline_id`, `status`, `last_run`, and `row_count`.
3. **AI Integration:** Building a bridge to Groq API for rapid prototyping of UI components.
4. **UI/UX Engineering:** Implementing custom CSS and Streamlit columns for a professional dashboard feel.
5. **Observability Logic:** Integrating automated status checks and conditional alerting.

---

## 💻 Code Explanation & Module Breakdown

### `app.py` (The Heart)
The main application handles the UI lifecycle. It uses `st.set_page_config` for enterprise branding and `st.metric` for immediate KPI visibility.
- **Logic:** Decoupled data loading (`load_pipeline_data`) with error handling.
- **UI:** Custom CSS injection for a dark-mode, premium aesthetic.

### `ai_engine.py` (The Intelligence)
A utility script that leverages the Groq SDK to call the Llama 3.1 8b model. This allows for:
- Automated code generation for new dashboard features.
- Dynamic prompt engineering based on the current metadata state.

---

## 🛡️ Security, Scalability & Best Practices
- **Security:** API credentials managed via `.env` and strictly excluded from version control.
- **Scalability:** The dashboard is built to handle horizontal scaling of metadata sources. The Pandas engine can easily be replaced with a SQL backend (Snowflake/BigQuery) as data volume grows.
- **Data Governance:** Implements a "Metadata First" strategy, ensuring all pipeline activity is logged and auditable.
- **Error Handling:** Idempotent design ensures the dashboard remains functional even if the metadata source is partially corrupted.

---

## 📈 Performance Tuning & Optimization
- **Data Caching:** Leverages Streamlit's session state and caching for rapid data reloading.
- **Metadata Weight:** Uses lightweight JSON for status tracking to ensure sub-second UI responsiveness.

---

## 🚀 Future Improvements
- **Medallion Integration:** Direct monitoring of Bronze, Silver, and Gold layers.
- **Real-time Webhooks:** Integrating Slack/Teams alerts for `status == "Failed"`.
- **Predictive RCA:** Using Llama 3.1 to predict pipeline failures based on historical row-count trends.

---

## 📜 Engineering Log
For a detailed iteration-by-iteration log of development, decisions, and challenges, see the [archive.md](archive/archive.md).

---
**Developed by:** Senior Data Engineering Team
**Domain:** E-Commerce Analytics
**Lab:** 1 (AI-Generated Dashboard)
