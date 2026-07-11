# Deployment Guide

This project uses a split deployment: **frontend on Vercel**, **backend on Azure App Service**.

## Architecture Overview

```
Frontend (Vercel)              Backend (Azure App Service)
┌──────────────────┐           ┌──────────────────────────┐
│  Next.js App     │──HTTPS──▶│  FastAPI (Python 3.12)   │
│  (frontend/)     │           │  Gunicorn + Uvicorn      │
│                  │           │                          │
│  Env vars:       │           │  Env vars:               │
│  NEXT_PUBLIC_    │           │  SQLITE_DB_PATH          │
│  API_URL         │           │  ALLOWED_ORIGINS         │
└──────────────────┘           │                          │
                               │  SQLite DB on /home      │
                               │  (persistent storage)    │
                               └──────────────────────────┘
```

| Component | Platform | Tier | Runtime |
|---|---|---|---|
| Frontend | Vercel | Free (Hobby) | Next.js / Node.js |
| Backend | Azure App Service | F1 (Free) | Linux / Python 3.12 |
| Database | SQLite on Azure | — | Persisted at `SQLITE_DB_PATH` |
| CI/CD | GitHub Actions | — | OIDC authentication |

---

## Frontend — Vercel

The frontend deployment is unchanged from before.

1. Go to [Vercel Dashboard](https://vercel.com/) → **Add New > Project**.
2. Import the `fireflyClone` GitHub repository.
3. Configure:
   - **Name**: `firefly-clone`
   - **Framework Preset**: Next.js (auto-detected)
   - **Root Directory**: `frontend`
4. Set environment variable:
   - `NEXT_PUBLIC_API_URL` = `https://<your-azure-backend>.azurewebsites.net/api`
5. Deploy.

---

## Backend — Azure App Service

The backend runs on Azure App Service (F1 free tier, Linux, Python 3.12). It is deployed automatically via GitHub Actions on every push to `main`.

### How Deployment Works

1. **GitHub Actions workflow** at `.github/workflows/main_fireflies-backend.yml` triggers on push to `main`.
2. The **build job** checks out the repo, installs dependencies from `backend/requirements.txt`, and uploads only the `backend/` directory as a deployment artifact.
3. The **deploy job** authenticates to Azure using OIDC (federated credentials via a user-assigned managed identity — no passwords/secrets stored in GitHub), then deploys the artifact to the App Service.
4. Azure's **Oryx build system** (`SCM_DO_BUILD_DURING_DEPLOYMENT=true`) runs `pip install` on the server side during deployment, so the virtual environment is not included in the artifact.

### Azure App Service Configuration

These settings are configured in the Azure Portal under **Configuration**:

**General Settings:**
- **Startup Command**: `gunicorn -w 2 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000 app.main:app`

**Environment Variables (Application Settings):**

| Variable | Value | Purpose |
|---|---|---|
| `SQLITE_DB_PATH` | `/home/data/fireflies.db` | Persistent database location (Azure's `/home` survives restarts and redeployments) |
| `ALLOWED_ORIGINS` | `https://firefly-clone.vercel.app` | CORS — your exact frontend URL |
| `SCM_DO_BUILD_DURING_DEPLOYMENT` | `true` | Tells Oryx to run pip install during deployment (set by Azure automatically) |

### Database Persistence

Azure App Service's `/home` directory is **persistent, writable storage** that survives:
- App restarts
- Redeployments
- Platform updates

By setting `SQLITE_DB_PATH=/home/data/fireflies.db`, the SQLite database is stored on this persistent filesystem. No seed-file-copy workaround is needed (unlike the previous Vercel deployment).

On first startup, the app automatically creates the database and seeds it with sample data via `Base.metadata.create_all()` and `seed_database()` in the lifespan handler.

### CORS

The backend reads `ALLOWED_ORIGINS` from the environment. Set it to your exact Vercel frontend URL. Multiple origins can be comma-separated:

```
ALLOWED_ORIGINS=https://firefly-clone.vercel.app,https://custom-domain.com
```

If unset, it defaults to localhost origins for local development.

---

## Local Development

No changes to the local development workflow:

```bash
# Backend
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm run dev
```

The backend uses `./fireflies.db` by default when `SQLITE_DB_PATH` is not set.
