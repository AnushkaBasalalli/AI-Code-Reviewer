"""Pydantic models for request/response validation."""
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

class CodeReviewRequest(BaseModel):
    """Request model for code review."""
    code: str = Field(..., description="The source code to review")
    language: str = Field(..., description="Programming language (python, javascript, java)")
    
class Issue(BaseModel):
    """Model for a code issue."""
    severity: str = Field(..., description="Issue severity: error, warning, info")
    line: Optional[int] = Field(None, description="Line number where issue occurs")
    column: Optional[int] = Field(None, description="Column number where issue occurs")
    message: str = Field(..., description="Issue description")
    rule: Optional[str] = Field(None, description="Linter rule or check name")
    
class Suggestion(BaseModel):
    """Model for a code suggestion."""
    type: str = Field(..., description="Suggestion type: refactor, optimization, best_practice")
    description: str = Field(..., description="Suggestion description")
    priority: str = Field(..., description="Priority: high, medium, low")
    
class SecurityWarning(BaseModel):
    """Model for a security warning."""
    severity: str = Field(..., description="Security severity: critical, high, medium, low")
    vulnerability_type: str = Field(..., description="Type of vulnerability")
    description: str = Field(..., description="Security issue description")
    recommendation: str = Field(..., description="How to fix the security issue")
    
class ComplexityMetric(BaseModel):
    """Model for complexity metrics."""
    cyclomatic_complexity: Optional[float] = Field(None, description="Cyclomatic complexity")
    maintainability_index: Optional[float] = Field(None, description="Maintainability index")
    lines_of_code: Optional[int] = Field(None, description="Lines of code")
    function_count: Optional[int] = Field(None, description="Number of functions")
    
class CodeReviewResponse(BaseModel):
    """Response model for code review."""
    issues: List[Issue] = Field(default_factory=list, description="List of code issues")
    suggestions: List[Suggestion] = Field(default_factory=list, description="List of suggestions")
    security_warnings: List[SecurityWarning] = Field(default_factory=list, description="List of security warnings")
    refactored_code: Optional[str] = Field(None, description="Refactored version of the code")
    complexity_metrics: Optional[ComplexityMetric] = Field(None, description="Code complexity metrics")
    summary: Optional[str] = Field(None, description="Overall review summary")

