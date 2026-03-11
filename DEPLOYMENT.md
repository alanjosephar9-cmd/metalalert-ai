# MetalAlert AI V2 Deployment Guide

This project is optimized for hybrid cloud deployment: **Netlify** for the frontend and **Render** for the AI-driven backend.

## 1. Frontend Deployment (Netlify)
1. Sign in to [Netlify](https://www.netlify.com/).
2. Click **Add new site** > **Import an existing project**.
3. Select the `frontend` directory as the Root Directory.
4. **Build Settings**:
   - Build Command: `npm run build`
   - Publish Directory: `frontend/.next`
5. **Environment Variables**:
   - `NEXT_PUBLIC_API_URL`: Your Render backend URL (e.g., `https://metalalert-api.onrender.com`).

## 2. Backend Deployment (Render)
1. Create a "Web Service" on [Render.com](https://render.com/).
2. Select the `backend` Root Directory.
3. **Build Settings**:
   - Runtime: `Python` (Python 3.10+ recommended)
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn main:app --host 0.0.0.0 --port 10000`
4. **Persistence (Crucial for SQLite)**:
   - Go to **Advanced** > **Add Disk**.
   - Mount Path: `/data`
   - Size: 1GB
   - *Update your backend `.env` to set the database path to `/data/metalalert.db`.*
5. **Environment Variables**:
   - `FRED_API_KEY`
   - `NEWS_API_KEY`
   - `TELEGRAM_BOT_TOKEN`
   - `TELEGRAM_CHAT_ID`
   - `WHATSAPP_CLOUD_TOKEN` (Optional)

## 3. Important Notes
- **AI Model Download**: The first deployment will take 5-10 minutes as Render downloads the FinBERT model (450MB). This is normal.
- **Keeping the Scheduler Alive**: Render's free tier spins down after 15 mins. Use a service like [UptimeRobot](https://uptimerobot.com/) to ping your backend URL every 5 minutes. This ensures the 5-minute price tracking scheduler never stops.
