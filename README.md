# AI Code Reviewer

A full-stack web application for intelligent code review using AI, static analysis, and complexity metrics.

## 🚀 Features

- **AI-Powered Review**: Uses OpenAI GPT-4 for intelligent code analysis
- **Static Analysis**: Integrates with pylint (Python) and eslint (JavaScript)
- **Complexity Metrics**: Uses radon for Python complexity analysis
- **Multi-language Support**: Python, JavaScript, and Java
- **Comprehensive Output**: 
  - Code issues (errors, warnings, info)
  - Suggestions (refactoring, optimization, best practices)
  - Security warnings
  - Refactored code suggestions
  - Complexity metrics (cyclomatic complexity, maintainability index, LOC, function count)

## 📁 Project Structure

```
.
├── backend/           # FastAPI backend
│   ├── app/
│   │   ├── routes/    # API routes
│   │   ├── services/  # Business logic services
│   │   ├── models.py  # Pydantic models
│   │   ├── config.py  # Configuration
│   │   └── main.py    # FastAPI application
│   ├── requirements.txt
│   └── README.md
├── frontend/          # React frontend
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   └── App.jsx
│   ├── package.json
│   └── README.md
└── README.md
```

## 🛠️ Setup

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

5. Install optional linters (for better analysis):
```bash
# For Python
pip install pylint

# For JavaScript (requires Node.js)
npm install -g eslint
```

6. Run the server:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. (Optional) Configure API URL in `.env`:
```
REACT_APP_API_URL=http://localhost:8000
```

4. Start the development server:
```bash
npm start
```

The app will open at `http://localhost:3000`

## 📖 API Documentation

Once the backend is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### API Endpoints

#### POST `/api/review/`
Review code and get comprehensive analysis.

**Request:**
```json
{
  "code": "def hello():\n    print('Hello')",
  "language": "python"
}
```

**Response:**
```json
{
  "issues": [
    {
      "severity": "warning",
      "line": 1,
      "message": "Missing docstring",
      "rule": "missing-docstring"
    }
  ],
  "suggestions": [
    {
      "type": "best_practice",
      "description": "Add type hints",
      "priority": "medium"
    }
  ],
  "security_warnings": [],
  "refactored_code": "def hello() -> None:\n    \"\"\"Print hello message.\"\"\"\n    print('Hello')",
  "complexity_metrics": {
    "cyclomatic_complexity": 1.0,
    "maintainability_index": 100.0,
    "lines_of_code": 2,
    "function_count": 1
  },
  "summary": "Code review completed."
}
```

## 🏗️ Architecture

### Backend Architecture

- **Clean Architecture**: Separation of concerns with routes, services, and models
- **Modular Services**:
  - `llm_service.py`: OpenAI integration for AI-powered reviews
  - `linter_service.py`: Static analysis with pylint/eslint
  - `complexity_service.py`: Complexity metrics with radon
- **Type Safety**: Pydantic models for request/response validation
- **Error Handling**: Comprehensive error handling and fallbacks

### Frontend Architecture

- **Component-Based**: Modular React components
- **Service Layer**: API service abstraction
- **Responsive Design**: Modern UI with CSS Grid and Flexbox
- **Tabbed Results**: Organized display of review results

## 🔧 Configuration

### Backend Configuration

Edit `backend/app/config.py` or set environment variables:
- `OPENAI_API_KEY`: Your OpenAI API key (required for AI reviews)
- `OPENAI_MODEL`: Model to use (default: "gpt-4")
- `MAX_TOKENS`: Maximum tokens for LLM response (default: 2000)
- `TEMPERATURE`: LLM temperature (default: 0.3)

### Frontend Configuration

Set `REACT_APP_API_URL` in `.env` to point to your backend URL.

## 📝 Usage

1. Start the backend server (port 8000)
2. Start the frontend development server (port 3000)
3. Open `http://localhost:3000` in your browser
4. Select a programming language
5. Enter code (or load sample code)
6. Click "Review Code"
7. View results in the right panel

## 🧪 Testing

### Backend
```bash
cd backend
pytest  # If tests are added
```

### Frontend
```bash
cd frontend
npm test
```

## 📦 Dependencies

### Backend
- FastAPI: Web framework
- OpenAI: LLM integration
- Pylint: Python static analysis
- Radon: Python complexity metrics
- Uvicorn: ASGI server

### Frontend
- React: UI framework
- Axios: HTTP client

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- OpenAI for GPT models
- Pylint and ESLint communities
- Radon for complexity analysis

