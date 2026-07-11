# Deployment Guide: Vercel (Frontend & Backend)

Because this app relies on SQLite (a file-based database) and is intended solely as a demo, we are hosting both the frontend and backend on Vercel's serverless environment.

**Important Note on Persistence:** 
Vercel serverless functions have an ephemeral, read-only file system. To make the app functional, we bundle a pre-seeded SQLite database (`fireflies.seed.db`) with the backend code. On every cold start, the backend copies this file to Vercel's ephemeral `/tmp` directory. 
This means:
- The app will always load with 8 fully populated meetings.
- Any meetings you create, edit, or delete will work normally during your session.
- However, after a few minutes of inactivity (when the Vercel function spins down), your changes will be reset. This is an accepted trade-off to keep the entire stack on Vercel's free tier without migrating to PostgreSQL.

Follow these steps exactly in order:

## Step 1: Push to GitHub
Make sure your latest code is pushed to your new GitHub repository:
```bash
git add .
git commit -m "Configure deployment for Vercel"
git push
```

## Step 2: Deploy Backend to Vercel
1. Go to [Vercel Dashboard](https://vercel.com/) and click **Add New > Project**.
2. Connect your `fireflyClone` GitHub repository.
3. Configure the project:
   - **Name**: `fireflies-backend`
   - **Framework Preset**: Other
   - **Root Directory**: `backend` *(very important!)*
4. Expand **Environment Variables** and add:
   - `VERCEL` = `1`
   - `ALLOWED_ORIGINS` = `*` *(We will restrict this later!)*
5. Click **Deploy**.
6. **Copy your Backend URL** (e.g., `https://fireflies-backend-xyz.vercel.app`). Add `/api` to the end.

## Step 3: Deploy Frontend to Vercel
1. Go back to Vercel and click **Add New > Project**.
2. Import the same `fireflyClone` GitHub repository.
3. Configure the project:
   - **Name**: `firefly-clone`
   - **Framework Preset**: Next.js (should auto-detect)
   - **Root Directory**: `frontend` *(very important!)*
4. Expand **Environment Variables** and add:
   - `NEXT_PUBLIC_API_URL` = *(Paste the Backend URL from Step 2, e.g., `https://fireflies-backend-xyz.vercel.app/api`)*
5. Click **Deploy**.
6. Once deployed, **copy your Frontend URL** (e.g., `https://firefly-clone.vercel.app`).

## Step 4: Restrict Backend CORS
1. Go to your `fireflies-backend` project in Vercel > **Settings** > **Environment Variables**.
2. Edit the `ALLOWED_ORIGINS` variable:
   - `ALLOWED_ORIGINS` = *(Paste your exact Frontend URL from Step 3, e.g., `https://firefly-clone.vercel.app`)*
3. Save changes.
4. Go to the **Deployments** tab and click **Redeploy** on the latest deployment to apply the new environment variable.

That's it! You now have a fully functioning deployed clone.
