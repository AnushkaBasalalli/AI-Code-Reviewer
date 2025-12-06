# Complete Setup Guide - Step by Step

Follow these steps to get both backend and frontend running.

## Prerequisites Check

Before starting, make sure you have:
- ✅ Python 3.8 or higher installed
- ✅ Node.js 14+ and npm installed
- ✅ (Optional) OpenAI API key for AI-powered reviews

**Check your installations:**
```powershell
python --version
node --version
npm --version
```

---

## Step 1: Backend Setup

### 1.1 Navigate to Backend Directory
```powershell
cd backend
```

### 1.2 Create Virtual Environment (Recommended)
```powershell
python -m venv venv
```

### 1.3 Activate Virtual Environment

**On Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

If you get an execution policy error, run this first:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**On Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**On Linux/Mac:**
```bash
source venv/bin/activate
```

You should see `(venv)` in your prompt when activated.

### 1.4 Install Backend Dependencies
```powershell
pip install -r requirements.txt
```

This will install:
- FastAPI
- Uvicorn
- OpenAI
- Pydantic
- And other required packages

### 1.5 (Optional) Set Up OpenAI API Key

Create a `.env` file in the `backend` directory:
```powershell
# Create .env file
New-Item -Path .env -ItemType File
```

Edit the `.env` file and add:
```
OPENAI_API_KEY=your_openai_api_key_here
```

**Note:** The app works without OpenAI API key, but will use mock responses for AI reviews.

### 1.6 Start the Backend Server

**Option A: Using Python module (Recommended)**
```powershell
python -m uvicorn app.main:app --reload
```

**Option B: Using the batch file (Windows)**
```powershell
.\run.bat
```

**Option C: Using Python directly**
```powershell
python -m app.main
```

### 1.7 Verify Backend is Running

You should see output like:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [...]
INFO:     Started server process [...]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**Test the backend:**
- Open browser: `http://localhost:8000`
- Check API docs: `http://localhost:8000/docs`
- Health check: `http://localhost:8000/api/review/health`

**Keep this terminal window open!** The backend needs to keep running.

---

## Step 2: Frontend Setup

### 2.1 Open a NEW Terminal Window

**Important:** Keep the backend terminal running, and open a **new terminal window** for the frontend.

### 2.2 Navigate to Frontend Directory
```powershell
cd frontend
```

### 2.3 Install Frontend Dependencies
```powershell
npm install
```

This will install:
- React
- React DOM
- React Scripts (required for running the app)
- Axios
- And other required packages

**Important:** This step is REQUIRED. Without it, you'll get "react-scripts is not recognized" error.

This may take 2-5 minutes the first time. You'll see some deprecation warnings - these are normal and can be ignored.

### 2.4 (Optional) Configure API URL

If your backend is running on a different URL, create a `.env` file in the `frontend` directory:
```powershell
# Create .env file
New-Item -Path .env -ItemType File
```

Add this line:
```
REACT_APP_API_URL=http://localhost:8000
```

**Note:** This is optional - the default is already `http://localhost:8000`

### 2.5 Start the Frontend Development Server
```powershell
npm start
```

### 2.6 Verify Frontend is Running

You should see:
```
Compiled successfully!

You can now view ai-code-reviewer-frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.x.x:3000
```

The browser should automatically open to `http://localhost:3000`

---

## Step 3: Using the Application

1. **Open the app** in your browser: `http://localhost:3000`

2. **Select a programming language:**
   - Python
   - JavaScript
   - Java

3. **Enter your code** in the editor, or click "Load Sample Code" to test

4. **Click "Review Code"** button

5. **View results** in the right panel:
   - Summary tab: Overall review summary
   - Issues tab: Errors, warnings, and info messages
   - Suggestions tab: Refactoring and optimization suggestions
   - Security tab: Security warnings and vulnerabilities
   - Refactored Code tab: Improved version of your code
   - Metrics tab: Complexity metrics

---

## Quick Reference Commands

### Backend (Terminal 1)
```powershell
cd backend
.\venv\Scripts\Activate.ps1  # Activate venv (first time)
python -m uvicorn app.main:app --reload
```

### Frontend (Terminal 2)
```powershell
cd frontend
npm start
```

---

## Troubleshooting

### Backend Issues

**Port 8000 already in use:**
```powershell
# Use a different port
python -m uvicorn app.main:app --reload --port 8001
```

**Import errors:**
- Make sure you're in the `backend` directory
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

**Module not found:**
```powershell
pip install -r requirements.txt
```

### Frontend Issues

**Port 3000 already in use:**
- The app will ask if you want to use a different port
- Type `Y` and press Enter

**npm install fails:**
```powershell
# Clear cache and reinstall
npm cache clean --force
npm install
```

**Can't connect to backend:**
- Make sure backend is running on port 8000
- Check backend terminal for errors
- Verify CORS settings in `backend/app/config.py`

### Both Services

**To stop the servers:**
- Press `Ctrl + C` in each terminal window

**To restart:**
- Backend: Just run the uvicorn command again
- Frontend: Run `npm start` again

---

## Optional: Install Linters for Better Analysis

### Python (Pylint)
```powershell
pip install pylint
```

### JavaScript (ESLint)
```powershell
npm install -g eslint
```

### Python Complexity (Radon)
```powershell
pip install radon
```

**Note:** The app works without these, but static analysis will be limited.

---

## Summary

1. ✅ Backend running on `http://localhost:8000`
2. ✅ Frontend running on `http://localhost:3000`
3. ✅ Open `http://localhost:3000` in browser
4. ✅ Start reviewing code!

For more details, see:
- `README.md` - Full documentation
- `QUICKSTART.md` - Quick reference
- `backend/TROUBLESHOOTING.md` - Common issues and solutions

