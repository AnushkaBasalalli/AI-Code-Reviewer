# Frontend Installation Guide

## Quick Fix for "react-scripts is not recognized"

If you see the error `'react-scripts' is not recognized as an internal or external command`, it means dependencies haven't been installed yet.

### Solution:

```powershell
cd frontend
npm install
```

Wait for the installation to complete (2-5 minutes), then run:
```powershell
npm start
```

## Complete Installation Steps

1. **Navigate to frontend directory:**
   ```powershell
   cd frontend
   ```

2. **Install all dependencies:**
   ```powershell
   npm install
   ```

3. **Verify installation:**
   - You should see a `node_modules` folder created
   - Installation completes with "added X packages"

4. **Start the development server:**
   ```powershell
   npm start
   ```

## Common Issues

### Issue: npm install fails

**Solution 1: Clear npm cache**
```powershell
npm cache clean --force
npm install
```

**Solution 2: Delete node_modules and reinstall**
```powershell
Remove-Item -Recurse -Force node_modules
Remove-Item package-lock.json
npm install
```

### Issue: Port 3000 already in use

When running `npm start`, if port 3000 is busy:
- Type `Y` when prompted to use a different port
- Or manually specify: `set PORT=3001 && npm start`

### Issue: Slow installation

- This is normal for the first install
- react-scripts and its dependencies are large
- Be patient, it only needs to be done once

## What gets installed?

- **react** (^18.2.0) - React library
- **react-dom** (^18.2.0) - React DOM rendering
- **react-scripts** (5.0.1) - Build tools and scripts
- **axios** (^1.6.0) - HTTP client for API calls
- Plus ~1300+ dependencies required by react-scripts

## After Installation

Once `npm install` completes successfully:
- You can run `npm start` anytime
- You don't need to run `npm install` again unless you add new packages
- The `node_modules` folder contains all dependencies (don't delete it)

