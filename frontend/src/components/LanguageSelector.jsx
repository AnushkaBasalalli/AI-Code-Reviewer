import React from 'react';

const LanguageSelector = ({ language, onLanguageChange }) => {
  return (
    <div className="language-selector">
      <label htmlFor="language-select">Programming Language:</label>
      <select
        id="language-select"
        value={language}
        onChange={(e) => onLanguageChange(e.target.value)}
      >
        <option value="python">Python</option>
        <option value="javascript">JavaScript</option>
        <option value="java">Java</option>
      </select>
    </div>
  );
};

export default LanguageSelector;

