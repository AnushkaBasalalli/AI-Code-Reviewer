"""Routes for code review API."""
from fastapi import APIRouter, HTTPException
from app.models import CodeReviewRequest, CodeReviewResponse
from app.services.llm_service import LLMService
from app.services.linter_service import LinterService
from app.services.complexity_service import ComplexityService

router = APIRouter(prefix="/api/review", tags=["review"])

llm_service = LLMService()
linter_service = LinterService()
complexity_service = ComplexityService()

@router.post("/", response_model=CodeReviewResponse)
async def review_code(request: CodeReviewRequest):
    """
    Review code using AI, static analysis, and complexity metrics.
    
    Args:
        request: Code review request with code and language
        
    Returns:
        Comprehensive code review response
    """
    if not request.code.strip():
        raise HTTPException(status_code=400, detail="Code cannot be empty")
    
    valid_languages = ["python", "javascript", "java"]
    if request.language.lower() not in valid_languages:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported language. Supported languages: {', '.join(valid_languages)}"
        )
    
    try:
        # Run all analysis in parallel (simulated with sequential calls)
        llm_result = llm_service.review_code(request.code, request.language)
        linter_issues = linter_service.analyze(request.code, request.language)
        complexity_metrics = complexity_service.calculate_metrics(request.code, request.language)
        
        # Combine results
        # Merge linter issues with LLM issues
        all_issues = llm_result.get("issues", []) + linter_issues
        
        # Combine security warnings from LLM
        security_warnings = llm_result.get("security_warnings", [])
        
        # Get suggestions from LLM
        suggestions = llm_result.get("suggestions", [])
        
        # Get refactored code from LLM
        refactored_code = llm_result.get("refactored_code")
        
        # Get summary from LLM
        summary = llm_result.get("summary", "Code review completed.")
        
        return CodeReviewResponse(
            issues=all_issues,
            suggestions=suggestions,
            security_warnings=security_warnings,
            refactored_code=refactored_code,
            complexity_metrics=complexity_metrics,
            summary=summary
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error reviewing code: {str(e)}")

@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "AI Code Reviewer API"}

