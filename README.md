# FCB Enterprise Data Monitor

Snowflake cost, usage, and health insights dashboard for First Citizens Bank — Data Platforms team.

**Stack:** FastAPI · Streamlit · Snowflake · DuckDB · Python 3.12+

---

## Project Structure

```
fcb-data-monitor/
├── app/
│   ├── api/            # FastAPI route handlers
│   ├── core/           # Config, Snowflake client
│   ├── models/         # Pydantic response schemas
│   └── services/       # Data layer: costs, recommendations
├── streamlit_app/
│   ├── app.py          # Streamlit entrypoint
│   └── pages/          # Multi-page app (Overview, Costs, Storage, etc.)
├── tests/              # Pytest unit tests
├── docs/               # Architecture diagram, notes
├── main.py             # FastAPI app entrypoint
├── requirements.txt
└── .env.example
```

## Setup

```bash
# 1. Clone and enter
git clone <repo-url>
cd fcb-data-monitor

# 2. Create virtualenv
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env with your Snowflake credentials

# 5. Run FastAPI backend
uvicorn main:app --reload
# API docs at http://localhost:8000/docs

# 6. Run Streamlit dashboard (separate terminal)
streamlit run streamlit_app/app.py
```

## Running Tests

```bash
pytest tests/ -v
```

## Week-by-Week Progress

| Week | Goal | Status |
|------|------|--------|
| 1 | Setup & Discovery | 🔄 In progress |
| 2 | Data Layer | ⬜ Upcoming |
| 3 | FastAPI Backend | ⬜ Upcoming |
| 4 | Streamlit Dashboard | ⬜ Upcoming |
| 5 | Polish & Present | ⬜ Upcoming |
