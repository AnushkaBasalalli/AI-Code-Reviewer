# Troubleshooting Guide

## Common Issues and Solutions

### Issue: `uvicorn app.main:app --reload` not working

**Symptoms:**
- Command not found error
- Import errors
- Module not found errors

**Solutions:**

1. **Make sure you're in the backend directory:**
   ```powershell
   cd backend
   ```

2. **Use Python module syntax instead:**
   ```powershell
   python -m uvicorn app.main:app --reload
   ```

3. **Check if uvicorn is installed:**
   ```powershell
   pip list | Select-String uvicorn
   ```
   If not installed:
   ```powershell
   pip install uvicorn[standard]
   ```

4. **Install all dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

5. **Use the run script:**
   - Windows: `.\run.bat`
   - Linux/Mac: `./run.sh`

### Issue: Import errors (ModuleNotFoundError)

**Solutions:**

1. **Make sure you're running from the backend directory:**
   ```powershell
   cd backend
   python -m uvicorn app.main:app --reload
   ```

2. **Check Python path:**
   ```powershell
   python -c "import sys; print('\n'.join(sys.path))"
   ```

3. **Install missing dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

### Issue: Port 8000 already in use

**Solutions:**

1. **Use a different port:**
   ```powershell
   python -m uvicorn app.main:app --reload --port 8001
   ```

2. **Find and kill the process using port 8000:**
   ```powershell
   # Find process
   netstat -ano | findstr :8000
   # Kill process (replace PID with actual process ID)
   taskkill /PID <PID> /F
   ```

### Issue: CORS errors in frontend

**Solutions:**

1. **Check backend is running:**
   ```powershell
   curl http://localhost:8000/api/review/health
   ```

2. **Verify CORS settings in `app/config.py`:**
   ```python
   CORS_ORIGINS: list = ["http://localhost:3000", "http://localhost:5173"]
   ```

3. **Make sure frontend URL matches CORS origins**

### Issue: OpenAI API errors

**Solutions:**

1. **Check if API key is set:**
   - Create `.env` file in backend directory
   - Add: `OPENAI_API_KEY=your_key_here`

2. **Verify API key is valid:**
   - Check OpenAI dashboard
   - Ensure you have API credits

3. **The app works without OpenAI:**
   - It will use mock responses if OpenAI is not configured
   - Static analysis and complexity metrics still work

### Issue: Linter not found (pylint/eslint)

**Solutions:**

1. **For Python (pylint):**
   ```powershell
   pip install pylint
   ```

2. **For JavaScript (eslint):**
   ```powershell
   npm install -g eslint
   ```

3. **Note:** The app will still work without linters, just with reduced static analysis

### Issue: Virtual environment not activating

**Windows:**
```powershell
.\venv\Scripts\Activate.ps1
```

If you get an execution policy error:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### Issue: Python version compatibility

**Check Python version:**
```powershell
python --version
```

**Required:** Python 3.8 or higher

**If you have multiple Python versions:**
```powershell
python3 -m uvicorn app.main:app --reload
# or
py -3 -m uvicorn app.main:app --reload
```

## Still Having Issues?

1. **Check the error message carefully** - it usually tells you what's wrong
2. **Verify all dependencies are installed:** `pip install -r requirements.txt`
3. **Make sure you're in the correct directory:** `cd backend`
4. **Try running with verbose output:**
   ```powershell
   python -m uvicorn app.main:app --reload --log-level debug
   ```
5. **Check FastAPI documentation:** https://fastapi.tiangolo.com/

