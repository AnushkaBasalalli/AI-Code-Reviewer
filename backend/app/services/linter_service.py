"""Linter service for static code analysis."""
import subprocess
import tempfile
import os
import json
import re
from typing import List, Dict, Any
from app.models import Issue

class LinterService:
    """Service for running linters on code."""
    
    def analyze(self, code: str, language: str) -> List[Issue]:
        """
        Run appropriate linter based on language.
        
        Args:
            code: Source code to analyze
            language: Programming language
            
        Returns:
            List of issues found by the linter
        """
        if language.lower() == "python":
            return self._run_pylint(code)
        elif language.lower() == "javascript":
            return self._run_eslint(code)
        elif language.lower() == "java":
            return self._run_checkstyle(code)
        else:
            return []
    
    def _run_pylint(self, code: str) -> List[Issue]:
        """Run pylint on Python code."""
        issues = []
        
        try:
            # Create temporary file
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                f.write(code)
                temp_file = f.name
            
            try:
                # Run pylint
                result = subprocess.run(
                    ['pylint', '--output-format=json', temp_file],
                    capture_output=True,
                    text=True,
                    timeout=10
                )
                
                # Parse JSON output
                if result.stdout:
                    try:
                        pylint_issues = json.loads(result.stdout)
                        for item in pylint_issues:
                            issues.append(Issue(
                                severity=self._map_pylint_severity(item.get('type', '')),
                                line=item.get('line'),
                                column=item.get('column'),
                                message=item.get('message', ''),
                                rule=item.get('symbol', '')
                            ))
                    except json.JSONDecodeError:
                        # Fallback: parse text output
                        issues.extend(self._parse_pylint_text(result.stdout))
                        
            finally:
                os.unlink(temp_file)
                
        except subprocess.TimeoutExpired:
            issues.append(Issue(
                severity="warning",
                message="Pylint analysis timed out",
                rule="timeout"
            ))
        except FileNotFoundError:
            issues.append(Issue(
                severity="info",
                message="Pylint not installed. Install with: pip install pylint",
                rule="missing-tool"
            ))
        except Exception as e:
            issues.append(Issue(
                severity="warning",
                message=f"Error running pylint: {str(e)}",
                rule="error"
            ))
        
        return issues
    
    def _run_eslint(self, code: str) -> List[Issue]:
        """Run eslint on JavaScript code."""
        issues = []
        
        try:
            # Create temporary file
            with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False) as f:
                f.write(code)
                temp_file = f.name
            
            try:
                # Run eslint
                result = subprocess.run(
                    ['eslint', '--format=json', temp_file],
                    capture_output=True,
                    text=True,
                    timeout=10
                )
                
                # Parse JSON output
                if result.stdout:
                    try:
                        eslint_output = json.loads(result.stdout)
                        for file_data in eslint_output:
                            for message in file_data.get('messages', []):
                                issues.append(Issue(
                                    severity=self._map_eslint_severity(message.get('severity', 1)),
                                    line=message.get('line'),
                                    column=message.get('column'),
                                    message=message.get('message', ''),
                                    rule=message.get('ruleId', '')
                                ))
                    except json.JSONDecodeError:
                        pass
                        
            finally:
                os.unlink(temp_file)
                
        except subprocess.TimeoutExpired:
            issues.append(Issue(
                severity="warning",
                message="ESLint analysis timed out",
                rule="timeout"
            ))
        except FileNotFoundError:
            issues.append(Issue(
                severity="info",
                message="ESLint not installed. Install with: npm install -g eslint",
                rule="missing-tool"
            ))
        except Exception as e:
            issues.append(Issue(
                severity="warning",
                message=f"Error running eslint: {str(e)}",
                rule="error"
            ))
        
        return issues
    
    def _run_checkstyle(self, code: str) -> List[Issue]:
        """Run checkstyle on Java code (simplified implementation)."""
        issues = []
        
        # Basic pattern-based checks for Java
        lines = code.split('\n')
        for i, line in enumerate(lines, 1):
            # Check for common issues
            if re.search(r'System\.out\.println', line):
                issues.append(Issue(
                    severity="warning",
                    line=i,
                    message="Consider using a logger instead of System.out.println",
                    rule="logging"
                ))
            if re.search(r'public\s+class\s+\w+\s*\{', line) and not re.search(r'@SuppressWarnings', line):
                # Check for missing documentation
                if i > 1 and not lines[i-2].strip().startswith('/**'):
                    issues.append(Issue(
                        severity="info",
                        line=i,
                        message="Consider adding JavaDoc comments",
                        rule="javadoc"
                    ))
        
        return issues
    
    def _map_pylint_severity(self, severity: str) -> str:
        """Map pylint severity to standard severity."""
        mapping = {
            'error': 'error',
            'warning': 'warning',
            'convention': 'info',
            'refactor': 'info',
            'fatal': 'error'
        }
        return mapping.get(severity.lower(), 'info')
    
    def _map_eslint_severity(self, severity: int) -> str:
        """Map eslint severity to standard severity."""
        if severity == 2:
            return 'error'
        elif severity == 1:
            return 'warning'
        else:
            return 'info'
    
    def _parse_pylint_text(self, output: str) -> List[Issue]:
        """Parse pylint text output as fallback."""
        issues = []
        # Pattern: filename:line:column: severity: message (rule)
        pattern = r'(.+?):(\d+):(\d+):\s+(\w+):\s+(.+?)\s+\((.+?)\)'
        
        for match in re.finditer(pattern, output):
            line = int(match.group(2))
            column = int(match.group(3))
            severity = self._map_pylint_severity(match.group(4))
            message = match.group(5)
            rule = match.group(6)
            
            issues.append(Issue(
                severity=severity,
                line=line,
                column=column,
                message=message,
                rule=rule
            ))
        
        return issues

