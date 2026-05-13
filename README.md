# MaintAI Deployment Guide

This folder contains the complete, production-ready code to deploy the MaintAI predictive maintenance dashboard and the backend model. It is separated into two components: the **Frontend** (Vite + React) and the **Backend** (FastAPI).

## Directory Structure
- `frontend/`: Contains the React dashboard application.
- `backend/`: Contains the FastAPI application and the exported XGBoost model for prediction.

---

## 1. Getting the Code

Before running or deploying the application, you need to get the code onto your local machine.

### Option A: Cloning from GitHub (If hosted on a Git repository)
If this repository is hosted on GitHub, you can clone it using Git:
```bash
git clone <YOUR_REPOSITORY_URL>
cd <REPOSITORY_NAME>
```

### Option B: Downloading as a ZIP file
If you received this project as a ZIP file or downloaded it directly from GitHub:
1. Extract the `.zip` file to your preferred location on your computer.
2. Open your terminal (or Command Prompt / PowerShell on Windows).
3. Navigate to the extracted folder:
   ```bash
   cd path/to/extracted/folder
   ```

---

## 2. Running Locally

Before deploying to the cloud, it is highly recommended to run the project locally to verify everything works correctly.

### Step 2.1: Run the Backend Locally
The backend serves the XGBoost predictive model using FastAPI. You need Python installed on your system.

1. Open a terminal and navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the FastAPI server:
   ```bash
   uvicorn app:app --reload
   ```
   *(Note: If `uvicorn` is not recognized, run `python -m uvicorn app:app --reload` instead).*
4. The API will now be available at `http://localhost:8000`. You can view the interactive API documentation at `http://localhost:8000/docs`.

### Step 2.2: Run the Frontend Locally
The frontend is built with React and Vite. You need Node.js installed on your system.

1. Open a **new** terminal window and navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install the Node dependencies:
   ```bash
   npm install
   ```
3. Start the Vite development server:
   ```bash
   npm run dev
   ```
4. Open your browser and go to `http://localhost:5173` to view the dashboard.

---

## 3. Deploying to the Cloud

Once you have verified the application runs locally, you can deploy it so it's accessible on the internet.

### 3.1 Deploying the Frontend (Vercel, Netlify, or similar)
The frontend is a static single-page application built with Vite. It can easily be deployed on any static hosting platform.

#### Deployment on Vercel (Recommended)
1. Push this code to a GitHub, GitLab, or Bitbucket repository.
2. Log in to [Vercel](https://vercel.com/) and create a "New Project".
3. Import your repository.
4. Set the **Root Directory** to `frontend`.
5. Vercel should auto-detect that it is a Vite project. The default settings will work:
   - **Framework Preset:** Vite
   - **Build Command:** `npm run build`
   - **Output Directory:** `dist`
6. Click **Deploy**. Your dashboard will be live in a few minutes.

#### Deployment on Netlify
1. Log in to [Netlify](https://www.netlify.com/) and select "Add new site" > "Import an existing project".
2. Connect your Git provider and select the repository.
3. In the configuration step:
   - **Base directory:** `frontend`
   - **Build command:** `npm run build`
   - **Publish directory:** `frontend/dist`
4. Click **Deploy site**.

---

### 3.2 Deploying the Backend (Render, Railway, Heroku)
The backend provides the API to run the XGBoost model predictions.

#### Deployment on Render
1. Log in to [Render](https://render.com/) and click "New" > "Web Service".
2. Connect your repository.
3. During setup, configure the following:
   - **Root Directory:** `backend`
   - **Environment:** Python
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app:app --host 0.0.0.0 --port $PORT`
4. Click **Create Web Service**.

### Connecting Frontend to Backend in Production
Once your backend is deployed and you receive a live URL (e.g., `https://maintai-backend.onrender.com`), update your frontend code to point to this new API instead of the mock data functions, then redeploy the frontend.
