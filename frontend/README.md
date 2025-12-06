# AI Code Reviewer - Frontend

React frontend for the AI Code Reviewer application.

## Features

- **Modern UI**: Clean, responsive design with gradient backgrounds
- **Code Editor**: Textarea-based code input with syntax highlighting support
- **Language Selection**: Support for Python, JavaScript, and Java
- **Results Display**: Tabbed interface showing:
  - Summary
  - Issues (errors, warnings, info)
  - Suggestions (refactoring, optimization, best practices)
  - Security Warnings
  - Refactored Code
  - Complexity Metrics
- **Sample Code**: Quick load sample code for testing

## Setup

1. Install dependencies:
```bash
npm install
```

2. Configure API URL (optional):
Create a `.env` file in the frontend directory:
```
REACT_APP_API_URL=http://localhost:8000
```

3. Start the development server:
```bash
npm start
```

The app will open at `http://localhost:3000`

## Build for Production

```bash
npm run build
```

This creates an optimized production build in the `build` folder.

## Project Structure

```
src/
  components/
    CodeEditor.jsx      # Code input component
    LanguageSelector.jsx # Language dropdown
    ResultsPanel.jsx    # Results display with tabs
  services/
    api.js             # API service for backend communication
  App.jsx              # Main application component
  index.js             # Application entry point
  index.css            # Global styles
```

## Usage

1. Select a programming language (Python, JavaScript, or Java)
2. Enter your code in the editor (or click "Load Sample Code")
3. Click "Review Code" to analyze
4. View results in the right panel across different tabs

## Technologies

- React 18
- Axios for API calls
- CSS3 for styling

