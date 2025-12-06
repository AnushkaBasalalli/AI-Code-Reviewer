#!/bin/bash
echo "Starting AI Code Reviewer Backend..."
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

