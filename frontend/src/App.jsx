import React, { useState } from 'react';
import CodeEditor from './components/CodeEditor';
import LanguageSelector from './components/LanguageSelector';
import ResultsPanel from './components/ResultsPanel';
import { reviewCode } from './services/api';
import './index.css';

function App() {
  const [code, setCode] = useState('');
  const [language, setLanguage] = useState('python');
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleReview = async () => {
    if (!code.trim()) {
      setError('Please enter some code to review');
      return;
    }

    setLoading(true);
    setError(null);
    setResults(null);

    try {
      const reviewResults = await reviewCode(code, language);
      setResults(reviewResults);
    } catch (err) {
      setError(err.message || 'An error occurred while reviewing the code');
    } finally {
      setLoading(false);
    }
  };

  const sampleCodes = {
    python: `def calculate_total(items):
    total = 0
    for item in items:
        total = total + item.price
    return total

class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
    
    def get_info(self):
        return f"{self.name} - {self.email}"`,
    javascript: `function calculateTotal(items) {
    let total = 0;
    for (let i = 0; i < items.length; i++) {
        total = total + items[i].price;
    }
    return total;
}

class User {
    constructor(name, email) {
        this.name = name;
        this.email = email;
    }
    
    getInfo() {
        return this.name + " - " + this.email;
    }
}`,
    java: `public class Calculator {
    public int calculateTotal(List<Item> items) {
        int total = 0;
        for (int i = 0; i < items.size(); i++) {
            total = total + items.get(i).getPrice();
        }
        return total;
    }
}

public class User {
    private String name;
    private String email;
    
    public User(String name, String email) {
        this.name = name;
        this.email = email;
    }
    
    public String getInfo() {
        return name + " - " + email;
    }
}`
  };

  const loadSampleCode = () => {
    setCode(sampleCodes[language] || '');
  };

  return (
    <div className="app-container">
      <header className="app-header">
        <h1>🤖 AI Code Reviewer</h1>
        <p>Intelligent code analysis with AI, static analysis, and complexity metrics</p>
      </header>

      <div className="main-content">
        <div className="input-section">
          <div className="input-controls">
            <LanguageSelector
              language={language}
              onLanguageChange={(lang) => {
                setLanguage(lang);
                setCode('');
                setResults(null);
              }}
            />
            <button
              className="review-button"
              onClick={handleReview}
              disabled={loading || !code.trim()}
            >
              {loading ? 'Reviewing...' : 'Review Code'}
            </button>
          </div>
          
          <div style={{ marginBottom: '10px' }}>
            <button
              onClick={loadSampleCode}
              style={{
                padding: '8px 16px',
                background: '#f0f0f0',
                border: '1px solid #ddd',
                borderRadius: '6px',
                cursor: 'pointer',
                fontSize: '14px'
              }}
            >
              Load Sample Code
            </button>
          </div>

          <CodeEditor
            code={code}
            onCodeChange={setCode}
            language={language}
          />
        </div>

        <ResultsPanel
          results={results}
          loading={loading}
          error={error}
        />
      </div>
    </div>
  );
}

export default App;

