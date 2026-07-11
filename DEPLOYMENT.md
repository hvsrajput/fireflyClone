# Deployment Guide: Vercel (Frontend) & Render (Backend)

Because this app relies on SQLite (a file-based database), deploying the backend to Vercel's ephemeral serverless environment would result in data loss on every restart. 

We are using a **Split Hosting** architecture:
- **Backend**: Hosted on Render with a Persistent Disk to ensure meeting data survives.
- **Frontend**: Hosted on Vercel for fast global edge delivery.

Follow these steps exactly in order:

## Step 1: Push to GitHub
Make sure your latest code is pushed to your new GitHub repository:
```bash
git add .
git commit -m "Configure deployment for Render and Vercel"
git push
```

## Step 2: Deploy Backend to Render
1. Go to [Render Dashboard](https://dashboard.render.com/) and create a new **Web Service**.
2. Connect your `fireflyClone` GitHub repository.
3. Use the following settings (many will be auto-filled from `render.yaml` if you use Render's Blueprint feature, but here they are for manual setup):
   - **Name**: `fireflies-backend`
   - **Root Directory**: `backend`
   - **Environment**: `Python`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. Under **Advanced**, add a **Disk**:
   - **Name**: `data`
   - **Mount Path**: `/var/data`
   - **Size**: 1 GB
5. Add **Environment Variables**:
   - `SQLITE_DB_PATH` = `sqlite:////var/data/fireflies.db`
   - `ALLOWED_ORIGINS` = `*` *(We will restrict this later!)*
6. Click **Create Web Service** and wait for it to deploy.
7. **Copy your Render URL** (e.g., `https://fireflies-backend.onrender.com`). Add `/api` to the end.

## Step 3: Deploy Frontend to Vercel
1. Go to [Vercel Dashboard](https://vercel.com/) and click **Add New > Project**.
2. Import your `fireflyClone` GitHub repository.
3. Configure the project:
   - **Framework Preset**: Next.js (should auto-detect)
   - **Root Directory**: `frontend`
4. Expand **Environment Variables** and add:
   - `NEXT_PUBLIC_API_URL` = *(Paste the Render URL from Step 2, e.g., `https://fireflies-backend.onrender.com/api`)*
5. Click **Deploy**.
6. Once deployed, **copy your Vercel URL** (e.g., `https://firefly-clone.vercel.app`).

## Step 4: Restrict Backend CORS
1. Go back to your **Render Dashboard** > **Environment**.
2. Update the `ALLOWED_ORIGINS` variable:
   - `ALLOWED_ORIGINS` = *(Paste your Vercel URL from Step 3, e.g., `https://firefly-clone.vercel.app`)*
3. Save changes. Render will automatically redeploy the backend with the restricted, secure CORS setting.

That's it! You now have a fully functioning, split-stack deployed clone.
