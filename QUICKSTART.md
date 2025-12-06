# Quick Start Guide

Get the AI Code Reviewer up and running in minutes!

## Prerequisites

- Python 3.8+ installed
- Node.js 14+ and npm installed
- OpenAI API key (optional, but recommended for AI-powered reviews)

## Step 1: Backend Setup

**Open Terminal 1:**

```powershell
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows PowerShell:
.\venv\Scripts\Activate.ps1
# On Windows CMD:
venv\Scripts\activate.bat
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Set up environment variables
# Create a .env file with:
# OPENAI_API_KEY=your_api_key_here

# Start the backend server
python -m uvicorn app.main:app --reload
```

The backend will run on `http://localhost:8000`

**Keep this terminal open!**

## Step 2: Frontend Setup

**Open a NEW Terminal 2:**

```powershell
# Navigate to frontend directory
cd frontend

# Install dependencies (REQUIRED - fixes "react-scripts not recognized" error)
npm install

# This may take 2-5 minutes. Deprecation warnings are normal.

# (Optional) Configure API URL in .env file:
# REACT_APP_API_URL=http://localhost:8000

# Start the development server
npm start
```

The frontend will open at `http://localhost:3000`

## Step 3: Use the Application

1. **Open** `http://localhost:3000` in your browser (should open automatically)
2. **Select** a programming language (Python, JavaScript, or Java)
3. **Enter** your code or click "Load Sample Code" to test
4. **Click** "Review Code" button
5. **View** results in the right panel across different tabs:
   - Summary: Overall review
   - Issues: Errors, warnings, info
   - Suggestions: Refactoring ideas
   - Security: Security warnings
   - Refactored Code: Improved version
   - Metrics: Complexity metrics

## Optional: Install Linters

For better static analysis:

### Python (Pylint)
```bash
pip install pylint
```

### JavaScript (ESLint)
```bash
npm install -g eslint
```

### Python Complexity (Radon)
```bash
pip install radon
```

## Troubleshooting

### Backend won't start
- Make sure port 8000 is not in use
- Check that all dependencies are installed: `pip install -r requirements.txt`
- Verify Python version: `python --version` (should be 3.8+)

### Frontend won't start
- Make sure port 3000 is not in use
- Check that Node.js is installed: `node --version`
- Reinstall dependencies: `rm -rf node_modules && npm install`

### API connection errors
- Verify backend is running on `http://localhost:8000`
- Check browser console for CORS errors
- Ensure `REACT_APP_API_URL` in frontend `.env` matches backend URL

### OpenAI API errors
- Verify your API key is set in backend `.env` file
- Check that you have API credits
- The app will work with mock responses if OpenAI is not configured

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check API documentation at `http://localhost:8000/docs` when backend is running
- Customize settings in `backend/app/config.py`

