"""LLM service for AI-powered code review."""
import json
import os
from typing import Dict, Any, List
from app.models import Issue, Suggestion, SecurityWarning
from app.config import settings

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

class LLMService:
    """Service for interacting with OpenAI API for code review."""
    
    def __init__(self):
        """Initialize the LLM service."""
        if OPENAI_AVAILABLE and settings.OPENAI_API_KEY:
            self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        else:
            self.client = None
    
    def review_code(self, code: str, language: str) -> Dict[str, Any]:
        """
        Review code using LLM and return structured analysis.
        
        Args:
            code: Source code to review
            language: Programming language
            
        Returns:
            Dictionary containing issues, suggestions, security warnings, and refactored code
        """
        if not self.client:
            return self._get_mock_response(code, language)
        
        prompt = self._build_prompt(code, language)
        
        try:
            response = self.client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": self._get_system_prompt()},
                    {"role": "user", "content": prompt}
                ],
                temperature=settings.TEMPERATURE,
                max_tokens=settings.MAX_TOKENS,
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            return self._parse_llm_response(result, code)
            
        except Exception as e:
            print(f"Error calling OpenAI API: {e}")
            return self._get_mock_response(code, language)
    
    def _build_prompt(self, code: str, language: str) -> str:
        """Build the prompt for code review."""
        return f"""Review the following {language} code and provide a comprehensive analysis.

Code:
```{language}
{code}
```

Provide a JSON response with the following structure:
{{
    "issues": [
        {{"severity": "error|warning|info", "line": <number>, "column": <number>, "message": "<description>", "rule": "<rule_name>"}}
    ],
    "suggestions": [
        {{"type": "refactor|optimization|best_practice", "description": "<description>", "priority": "high|medium|low"}}
    ],
    "security_warnings": [
        {{"severity": "critical|high|medium|low", "vulnerability_type": "<type>", "description": "<description>", "recommendation": "<fix>"}}
    ],
    "refactored_code": "<improved version of the code>",
    "summary": "<overall review summary>"
}}"""
    
    def _get_system_prompt(self) -> str:
        """Get the system prompt for the LLM."""
        return """You are an expert code reviewer. Analyze code for:
1. Bugs and errors
2. Code quality issues
3. Security vulnerabilities
4. Performance optimizations
5. Best practices
6. Code refactoring opportunities

Always provide actionable feedback and suggest concrete improvements."""
    
    def _parse_llm_response(self, result: Dict[str, Any], original_code: str) -> Dict[str, Any]:
        """Parse LLM response into structured format."""
        return {
            "issues": [Issue(**item) for item in result.get("issues", [])],
            "suggestions": [Suggestion(**item) for item in result.get("suggestions", [])],
            "security_warnings": [SecurityWarning(**item) for item in result.get("security_warnings", [])],
            "refactored_code": result.get("refactored_code", original_code),
            "summary": result.get("summary", "Code review completed.")
        }
    
    def _get_mock_response(self, code: str, language: str) -> Dict[str, Any]:
        """Return mock response when OpenAI is not available."""
        return {
            "issues": [
                Issue(
                    severity="warning",
                    line=1,
                    message="Mock: Consider adding type hints",
                    rule="type-hint"
                )
            ],
            "suggestions": [
                Suggestion(
                    type="best_practice",
                    description="Mock: Add docstrings to functions",
                    priority="medium"
                )
            ],
            "security_warnings": [],
            "refactored_code": code,
            "summary": "Mock review completed. Configure OPENAI_API_KEY for AI-powered reviews."
        }

