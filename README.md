# Real Estate AI Assistant — Workshop Starter Repository

**SarthTel Pvt. Ltd. | Two-Day (4-Hour) BCA College Workshop**

This is the **student starter repository** for the **AI-Powered Real Estate Customer Enquiry and Sales Assistant** workshop.

To keep our 4-hour workshop focused on Python business logic, Google Gemini, and LangGraph AI orchestration (without wasting time typing UI boilerplate), the Streamlit dashboard shell, JSON datasets, and storage helpers are pre-provided. During the workshop, we will live-code the 7 core segments together.

---

## What Is Pre-Provided vs. What We Will Live-Code

### Pre-Provided (Ready Out of the Box)
- `data/properties.json` & `data/leads.json` — Sample real estate listings and initial leads
- `config/settings.py` — Environment configuration and INR price formatting
- `services/storage.py` — Safe atomic JSON file read/write helpers
- `app.py` — Branded Streamlit sidebar and page navigation
- `dashboard/overview.py`, `dashboard/properties.py`, `dashboard/leads.py` — Complete Overview, Properties CRUD, and Leads Management pages

### Live-Coded in Class (7 Segments)
1. **Segment 1** — `services/property_service.py`: `search_properties()` & property type normalization
2. **Segment 2** — `services/lead_service.py`: `save_lead()` with duplicate-submission protection
3. **Segment 3** — `services/gemini_service.py`: `ExtractedRequirements`, `extract_requirements()`, and `generate_customer_response()`
4. **Segment 4** — `agent/state.py`: `RealEstateAgentState`
5. **Segment 5** — `agent/nodes.py`: `@tool` wrappers and 5 workflow nodes
6. **Segment 6** — `agent/graph.py`: `StateGraph` and conditional routing
7. **Segment 7** — `dashboard/assistant.py`: Connect `run_customer_enquiry()` to the chat UI

Follow `LIVE_CODING_GUIDE.md` during class for exact step-by-step instructions.

---

## Windows Setup Instructions (PowerShell)

1. Clone this repository and open the folder:
   ```powershell
   git clone <your-github-repo-url>
   cd workshop-starter
   ```

2. Create and activate a Python 3.11 virtual environment:
   ```powershell
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
   *(If PowerShell blocks script activation, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, or use `.\.venv\Scripts\python.exe` directly.)*

3. Install dependencies:
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Configure your Google Gemini API key:
   - Create a key at Google AI Studio: <https://aistudio.google.com/apikey>
   - Copy `.env.example` to `.env`:
     ```powershell
     Copy-Item .env.example .env
     ```
   - Edit `.env` and set `GOOGLE_API_KEY`:
     ```env
     GOOGLE_API_KEY=your_actual_api_key_here
     GEMINI_MODEL=gemini-3.5-flash-lite
     GEMINI_TEMPERATURE=0.2
     ```

5. Launch the starter app to verify everything works before coding:
   ```powershell
   .\.venv\Scripts\python.exe -m streamlit run app.py
   ```
