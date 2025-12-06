# AI Code Reviewer - Backend

FastAPI backend for AI-powered code review with static analysis and complexity metrics.

## Features

- **AI Code Review**: Uses OpenAI GPT-4 for intelligent code analysis
- **Static Analysis**: Integrates with pylint (Python) and eslint (JavaScript)
- **Complexity Metrics**: Uses radon for Python complexity analysis
- **Multi-language Support**: Python, JavaScript, and Java
- **Structured Output**: Returns issues, suggestions, security warnings, and refactored code

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

3. Install optional linters (for better analysis):
```bash
# For Python
pip install pylint

# For JavaScript (requires Node.js)
npm install -g eslint
```

4. Run the server:

**Option 1: Using uvicorn directly (recommended)**
```bash
python -m uvicorn app.main:app --reload
```

**Option 2: Using the run script**
- Windows: Double-click `run.bat` or run `.\run.bat` in PowerShell
- Linux/Mac: Run `./run.sh` or `bash run.sh`

**Option 3: Using Python directly**
```bash
python -m app.main
```

The API will be available at `http://localhost:8000`

**Note for Windows users:** Make sure you're in the `backend` directory when running the command. If you get import errors, ensure all dependencies are installed with `pip install -r requirements.txt`.

## API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### POST `/api/review/`
Review code and get comprehensive analysis.

**Request Body:**
```json
{
  "code": "def hello():\n    print('Hello')",
  "language": "python"
}
```

**Response:**
```json
{
  "issues": [...],
  "suggestions": [...],
  "security_warnings": [...],
  "refactored_code": "...",
  "complexity_metrics": {...},
  "summary": "..."
}
```

### GET `/api/review/health`
Health check endpoint.

## Architecture

- **routes/**: API route handlers
- **services/**: Business logic services
  - `llm_service.py`: OpenAI integration
  - `linter_service.py`: Static analysis
  - `complexity_service.py`: Complexity metrics
- **models.py**: Pydantic models for validation
- **config.py**: Configuration settings

