import React, { useState } from 'react';

const ResultsPanel = ({ results, loading, error }) => {
  const [activeTab, setActiveTab] = useState('summary');

  if (loading) {
    return (
      <div className="results-section">
        <div className="loading">Analyzing your code... ⚙️</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="results-section">
        <div className="error">{error}</div>
      </div>
    );
  }

  if (!results) {
    return (
      <div className="results-section">
        <div className="empty-state">
          <div className="empty-state-icon">📝</div>
          <p>Enter code and click "Review Code" to see results</p>
        </div>
      </div>
    );
  }

  const tabs = [
    { id: 'summary', label: 'Summary', count: null },
    { id: 'issues', label: 'Issues', count: results.issues?.length || 0 },
    { id: 'suggestions', label: 'Suggestions', count: results.suggestions?.length || 0 },
    { id: 'security', label: 'Security', count: results.security_warnings?.length || 0 },
    { id: 'refactored', label: 'Refactored Code', count: null },
    { id: 'metrics', label: 'Metrics', count: null },
  ];

  return (
    <div className="results-section">
      <div className="results-header">
        <h2>Review Results</h2>
      </div>

      <div className="results-tabs">
        {tabs.map((tab) => (
          <button
            key={tab.id}
            className={`tab-button ${activeTab === tab.id ? 'active' : ''}`}
            onClick={() => setActiveTab(tab.id)}
          >
            {tab.label}
            {tab.count !== null && tab.count > 0 && (
              <span style={{ marginLeft: '8px', background: '#667eea', color: 'white', padding: '2px 8px', borderRadius: '10px', fontSize: '12px' }}>
                {tab.count}
              </span>
            )}
          </button>
        ))}
      </div>

      <div className={`tab-content ${activeTab === 'summary' ? 'active' : ''}`}>
        {results.summary ? (
          <div className="summary">
            <h3>Review Summary</h3>
            <p>{results.summary}</p>
          </div>
        ) : (
          <div className="empty-state">No summary available</div>
        )}
      </div>

      <div className={`tab-content ${activeTab === 'issues' ? 'active' : ''}`}>
        {results.issues && results.issues.length > 0 ? (
          results.issues.map((issue, index) => (
            <div key={index} className={`issue-item ${issue.severity}`}>
              <div className="issue-header">
                <span className={`issue-severity ${issue.severity}`}>
                  {issue.severity}
                </span>
                {issue.line && (
                  <span className="issue-line">Line {issue.line}{issue.column && `:${issue.column}`}</span>
                )}
              </div>
              <div className="issue-message">{issue.message}</div>
              {issue.rule && <div className="issue-rule">Rule: {issue.rule}</div>}
            </div>
          ))
        ) : (
          <div className="empty-state">No issues found! ✅</div>
        )}
      </div>

      <div className={`tab-content ${activeTab === 'suggestions' ? 'active' : ''}`}>
        {results.suggestions && results.suggestions.length > 0 ? (
          results.suggestions.map((suggestion, index) => (
            <div key={index} className="suggestion-item">
              <div className="suggestion-header">
                <span className="suggestion-priority" style={{ background: suggestion.priority === 'high' ? '#f44336' : suggestion.priority === 'medium' ? '#ff9800' : '#4caf50', color: 'white' }}>
                  {suggestion.priority} priority
                </span>
                <span style={{ color: '#666', fontSize: '12px' }}>{suggestion.type}</span>
              </div>
              <div className="suggestion-description">{suggestion.description}</div>
            </div>
          ))
        ) : (
          <div className="empty-state">No suggestions at this time</div>
        )}
      </div>

      <div className={`tab-content ${activeTab === 'security' ? 'active' : ''}`}>
        {results.security_warnings && results.security_warnings.length > 0 ? (
          results.security_warnings.map((warning, index) => (
            <div key={index} className={`security-item ${warning.severity}`}>
              <div className="security-header">
                <span className={`security-severity ${warning.severity}`} style={{ background: warning.severity === 'critical' ? '#f44336' : warning.severity === 'high' ? '#ff9800' : warning.severity === 'medium' ? '#ffc107' : '#8bc34a', color: 'white' }}>
                  {warning.severity}
                </span>
                <span style={{ color: '#666', fontSize: '12px' }}>{warning.vulnerability_type}</span>
              </div>
              <div className="security-description">{warning.description}</div>
              <div className="security-recommendation">
                <strong>Recommendation:</strong> {warning.recommendation}
              </div>
            </div>
          ))
        ) : (
          <div className="empty-state">No security warnings! 🔒</div>
        )}
      </div>

      <div className={`tab-content ${activeTab === 'refactored' ? 'active' : ''}`}>
        {results.refactored_code ? (
          <div className="refactored-code">
            <h3 style={{ marginBottom: '15px', color: '#333' }}>Refactored Code:</h3>
            <pre>{results.refactored_code}</pre>
          </div>
        ) : (
          <div className="empty-state">No refactored code available</div>
        )}
      </div>

      <div className={`tab-content ${activeTab === 'metrics' ? 'active' : ''}`}>
        {results.complexity_metrics ? (
          <div className="complexity-metrics">
            {results.complexity_metrics.cyclomatic_complexity !== null && (
              <div className="metric-card">
                <div className="metric-label">Cyclomatic Complexity</div>
                <div className="metric-value">{results.complexity_metrics.cyclomatic_complexity.toFixed(1)}</div>
              </div>
            )}
            {results.complexity_metrics.maintainability_index !== null && (
              <div className="metric-card">
                <div className="metric-label">Maintainability Index</div>
                <div className="metric-value">{results.complexity_metrics.maintainability_index.toFixed(1)}</div>
              </div>
            )}
            {results.complexity_metrics.lines_of_code !== null && (
              <div className="metric-card">
                <div className="metric-label">Lines of Code</div>
                <div className="metric-value">{results.complexity_metrics.lines_of_code}</div>
              </div>
            )}
            {results.complexity_metrics.function_count !== null && (
              <div className="metric-card">
                <div className="metric-label">Functions</div>
                <div className="metric-value">{results.complexity_metrics.function_count}</div>
              </div>
            )}
          </div>
        ) : (
          <div className="empty-state">No complexity metrics available</div>
        )}
      </div>
    </div>
  );
};

export default ResultsPanel;

