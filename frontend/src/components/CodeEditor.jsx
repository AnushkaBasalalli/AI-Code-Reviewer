import React from 'react';

const CodeEditor = ({ code, onCodeChange, language }) => {
  const handleChange = (e) => {
    onCodeChange(e.target.value);
  };

  return (
    <div className="code-editor-container">
      <label htmlFor="code-editor">Enter your code:</label>
      <textarea
        id="code-editor"
        className="code-editor"
        value={code}
        onChange={handleChange}
        placeholder={`Enter your ${language} code here...`}
        spellCheck={false}
      />
    </div>
  );
};

export default CodeEditor;

