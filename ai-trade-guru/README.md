# AI Trade Guru

Behavioral analytics SaaS for Indian retail F&O traders.

## Architecture

```
ai-trade-guru/
├── backend/          FastAPI + Supabase + RQ workers
│   └── app/
│       ├── main.py
│       ├── core/         config, security
│       ├── api/v1/       route handlers
│       ├── services/     business logic (archetype engine, compliance, AI analysis)
│       ├── models/       pydantic schemas
│       ├── db/           supabase client
│       └── workers/      RQ background tasks
└── frontend/          Next.js 15 (to be scaffolded next)
```

## Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env           # fill in real values
uvicorn app.main:app --reload
```

Health check: `GET http://localhost:8000/health`

## TODO - Porting existing business logic

- [ ] `app/services/archetype_engine.py` — port the 12 trader archetype scoring rules
- [ ] `app/services/compliance_filter.py` — port SEBI compliance checks
- [ ] `app/models/` — define Pydantic schemas for Trade, User, Insight, Archetype
- [ ] Supabase schema — create tables: `trades`, `insights`, `users` (or link to Supabase auth)
- [ ] RQ worker deployment — separate Render service running `rq worker`

## Next Steps

1. Fill in `.env` with real Supabase/Razorpay/API keys
2. Test locally: `uvicorn app.main:app --reload`
3. Set up Supabase project + run schema
4. Push to GitHub, deploy to Render
5. Scaffold Next.js 15 frontend
