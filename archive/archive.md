# Engineering Archive: Shopify Pipeline Observability Hub

This document serves as a chronological log of all engineering decisions, implementations, and challenges encountered during the development of the E-Commerce Pipeline Health Dashboard.

## [2026-05-09] Project Initialization

### 1. Context & Scope
- **Objective:** Build a Sales Pipeline Health Dashboard using Streamlit and AI (Groq Llama 3.1 8b).
- **Domain:** E-Commerce Analytics.
- **Architectural Decision:** Using a metadata-driven approach where pipeline statuses are ingested from `metadata.json` and visualized via Streamlit.

### 2. Steps Taken
- **Directory Scaffolding:** Created `ecommerce-dashboard` root and `archive` sub-directory.
- **Security Setup:** Initialized `.gitignore` to prevent leakage of `.env` files and virtual environment artifacts.
- **Environment Setup:** Identified local virtual environment at `/Users/as-mac-1224/Documents/genai/data_pipeline/.venv`.

### 3. Decisions & Reasoning
- **Decision:** Use Groq API instead of local models.
  - **Reasoning:** Higher throughput and better logic generation for Python/Streamlit code snippets compared to smaller local instances.
- **Decision:** Decouple AI generation from the main app.
  - **Reasoning:** Created `ai_engine.py` to handle LLM interactions, keeping `app.py` clean and focused on UI.

### 4. Problems Faced
- **Issue:** Initial `run_command` calls for multi-file creation failed with permission/interaction errors.
- **Resolution:** Pivoted to using `write_to_file` which handled parent directory creation and file initialization successfully.

### [2026-05-09] Implementation - Step 2 to 4

### 1. Steps Taken
- **Metadata Generation:** Created `metadata.json` with expanded mock data for sales, inventory, customers, and fulfillment pipelines.
- **AI Engine Scaffolding:** Developed `ai_engine.py` using the Groq SDK to automate dashboard generation via Llama 3.1 8b.
- **Environment Update:** Configured `.env` with the necessary API credentials.

### 2. Decisions & Reasoning
- **Decision:** Expanded mock data to include 4 pipelines.
  - **Reasoning:** 2 pipelines were too simple to demonstrate the filtering and search capabilities planned for Step 7.
- **Decision:** Integrated `python-dotenv` and `groq` into the stack.
  - **Reasoning:** To ensure secure and standardized access to the LLM backend.

### 3. Problems Faced
- **Issue:** Persistent "permission" errors when attempting to run `python3` or `pip` commands via the agent interface.
- **Resolution:** Pivoted to providing pre-verified commands for the user to execute locally, ensuring the project remains on track despite tool constraints.

### [2026-05-09] Implementation - Step 6 & 7 Execution

### 1. Steps Taken
- **Dependency Installation:** Successfully installed `streamlit`, `pandas`, `python-dotenv`, and `groq` in the dedicated virtual environment.
- **Dashboard Launch:** Executed `streamlit run app.py`.
- **Feature Verification:** Confirmed that the "Senior-Level" enhancements (status cards, bar charts, and conditional alerts) are functional.

### 2. Decisions & Reasoning
- **Decision:** Integrated Custom CSS (Glassmorphism inspired) into the Streamlit app.
  - **Reasoning:** To meet the "WOW factor" requirement and ensure the UI feels premium rather than a standard MVP.
- **Decision:** Implemented a modular data loading function with error handling.
  - **Reasoning:** Prevents application crashes if the metadata source is missing or corrupted, a key requirement for production-grade reliability.

### 3. Problems Faced
- **Issue:** Streamlit onboarding prompt (email request) paused execution in the terminal.
- **Resolution:** Provided guidance to the user to bypass the prompt (Pressing 'Enter') to reach the dashboard.

### [2026-05-09] Final Optimization & Technical Debt Cleanup

### 1. Steps Taken
- **Linter Cleanup:** Resolved `FutureWarning` by migrating `Styler.applymap` to `Styler.map` in line with Pandas/Streamlit 2025/2026 standards.
- **Code Refinement:** Optimized `st.dataframe` rendering to ensure cross-version compatibility.

### 2. Decisions & Reasoning
- **Decision:** Proactive fixing of deprecation warnings.
  - **Reasoning:** In a production environment, warnings are "pre-failures." Fixing them now ensures the dashboard won't break during future package updates.

---
*Project Status: 100% Complete. Ready for GitHub Sync.*
