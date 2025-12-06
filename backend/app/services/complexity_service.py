"""Complexity metrics service using radon and other tools."""
import subprocess
import tempfile
import os
import json
import re
from typing import Optional, Dict, Any
from app.models import ComplexityMetric

class ComplexityService:
    """Service for calculating code complexity metrics."""
    
    def calculate_metrics(self, code: str, language: str) -> Optional[ComplexityMetric]:
        """
        Calculate complexity metrics for the code.
        
        Args:
            code: Source code to analyze
            language: Programming language
            
        Returns:
            ComplexityMetric object or None if calculation fails
        """
        if language.lower() == "python":
            return self._calculate_python_metrics(code)
        elif language.lower() == "javascript":
            return self._calculate_javascript_metrics(code)
        elif language.lower() == "java":
            return self._calculate_java_metrics(code)
        else:
            return None
    
    def _calculate_python_metrics(self, code: str) -> Optional[ComplexityMetric]:
        """Calculate metrics for Python code using radon."""
        try:
            # Create temporary file
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                f.write(code)
                temp_file = f.name
            
            try:
                # Calculate cyclomatic complexity
                cc_result = subprocess.run(
                    ['radon', 'cc', '--json', temp_file],
                    capture_output=True,
                    text=True,
                    timeout=10
                )
                
                # Calculate maintainability index
                mi_result = subprocess.run(
                    ['radon', 'mi', '--json', temp_file],
                    capture_output=True,
                    text=True,
                    timeout=10
                )
                
                # Parse results
                complexity_data = json.loads(cc_result.stdout) if cc_result.stdout else {}
                mi_data = json.loads(mi_result.stdout) if mi_result.stdout else {}
                
                # Extract metrics
                max_complexity = 0
                function_count = 0
                for file_path, functions in complexity_data.items():
                    for func in functions:
                        if isinstance(func, dict):
                            complexity = func.get('complexity', 0)
                            max_complexity = max(max_complexity, complexity)
                            function_count += 1
                
                maintainability = mi_data.get(temp_file, {}).get('mi', 0) if isinstance(mi_data, dict) else 0
                if isinstance(maintainability, dict):
                    maintainability = maintainability.get('mi', 0)
                
                lines_of_code = len([line for line in code.split('\n') if line.strip()])
                
                return ComplexityMetric(
                    cyclomatic_complexity=float(max_complexity) if max_complexity > 0 else None,
                    maintainability_index=float(maintainability) if maintainability > 0 else None,
                    lines_of_code=lines_of_code,
                    function_count=function_count
                )
                
            finally:
                os.unlink(temp_file)
                
        except subprocess.TimeoutExpired:
            return self._get_basic_metrics(code)
        except FileNotFoundError:
            return self._get_basic_metrics(code)
        except Exception as e:
            print(f"Error calculating Python metrics: {e}")
            return self._get_basic_metrics(code)
    
    def _calculate_javascript_metrics(self, code: str) -> Optional[ComplexityMetric]:
        """Calculate basic metrics for JavaScript code."""
        return self._get_basic_metrics(code)
    
    def _calculate_java_metrics(self, code: str) -> Optional[ComplexityMetric]:
        """Calculate basic metrics for Java code."""
        return self._get_basic_metrics(code)
    
    def _get_basic_metrics(self, code: str) -> ComplexityMetric:
        """Calculate basic metrics without external tools."""
        lines = code.split('\n')
        lines_of_code = len([line for line in lines if line.strip()])
        
        # Count functions/methods
        function_patterns = [
            r'def\s+\w+\s*\(',
            r'function\s+\w+\s*\(',
            r'public\s+\w+\s+\w+\s*\(',
            r'private\s+\w+\s+\w+\s*\(',
        ]
        function_count = sum(len(re.findall(pattern, code)) for pattern in function_patterns)
        
        # Simple complexity estimation based on control flow
        complexity_keywords = ['if', 'elif', 'else', 'for', 'while', 'switch', 'case', 'catch', 'except']
        estimated_complexity = sum(1 for line in lines for keyword in complexity_keywords if keyword in line)
        
        return ComplexityMetric(
            cyclomatic_complexity=float(estimated_complexity) if estimated_complexity > 0 else None,
            maintainability_index=None,
            lines_of_code=lines_of_code,
            function_count=function_count
        )

