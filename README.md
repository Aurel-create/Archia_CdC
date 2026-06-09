# Archia

GED intelligente pour cabinets comptables en zone OHADA.

**Stack :** FastAPI · React · Electron · PostgreSQL · Qdrant · Mistral Small

## Structure monorepo

```
Archia_CdC/
├── backend/          ← Dev A (FastAPI, Python) — ton périmètre
├── frontend/         ← Dev B (React + Electron) — squelette uniquement
├── shared/types/     ← contrats API (Dev A + Dev B ensemble)
├── docker-compose.yml
└── .github/workflows/
```

## Dev A — démarrage

```bash
docker compose up -d
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
# → http://localhost:8000/healthz
```

## Règle Git

- `backend/*` → Dev A uniquement
- `frontend/*` → Dev B uniquement
- `shared/*` → les deux (PR `shared/feat/`)
