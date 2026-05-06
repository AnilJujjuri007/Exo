# GitHub Setup Guide

Complete instructions for pushing your Trend Prediction project to GitHub.

## Prerequisites

1. **Git installed** - Download from https://git-scm.com/
2. **GitHub account** - Create at https://github.com/
3. **Your project folder** - The one with all the Python files

## Step-by-Step GitHub Setup

### Step 1: Create a GitHub Repository

1. Go to https://github.com/new
2. Enter repository name: `trend_prediction_project`
3. Add description: `Python ML pipeline for Excel data trend analysis and prediction`
4. Choose visibility: `Public` (free) or `Private`
5. Click "Create repository"

**Copy the repository URL** (you'll need it in Step 3)
Example: `https://github.com/yourusername/trend_prediction_project.git`

### Step 2: Initialize Git Locally

Open terminal/command prompt in your project folder:

```bash
# Initialize git
git init

# Check current status
git status
```

You should see all your Python files listed as "Untracked files".

### Step 3: Add Remote Repository

Replace `YOUR_GITHUB_URL` with the URL you copied in Step 1:

```bash
git remote add origin YOUR_GITHUB_URL

# Example:
# git remote add origin https://github.com/yourusername/trend_prediction_project.git

# Verify it worked
git remote -v
```

### Step 4: Configure Git (First Time Only)

```bash
# Set your GitHub email and name
git config --global user.email "your_email@example.com"
git config --global user.name "Your Name"

# Verify
git config --global user.email
git config --global user.name
```

### Step 5: Add Files to Staging

```bash
# Add all files
git add .

# Or add specific files
# git add main.py requirements.txt README.md

# Check what's staged
git status
```

You should see files in green (staged for commit).

### Step 6: Create First Commit

```bash
git commit -m "Initial commit: Trend prediction ML pipeline with Excel integration"

# Or with more detail:
# git commit -m "feat: Add trend prediction pipeline
# 
# - Data loading from Excel files
# - Trend analysis with moving averages
# - ML model training (Random Forest, Gradient Boosting)
# - Time series forecasting
# - Comprehensive logging"
```

### Step 7: Push to GitHub

```bash
# Set main branch and push
git branch -M main
git push -u origin main

# Future pushes are simpler:
# git push
```

You'll be prompted for GitHub credentials:
- **Username:** Your GitHub username
- **Password:** Create a Personal Access Token (see below)

## Authentication with Personal Access Token

If you get authentication errors:

### Create Personal Access Token

1. Go to https://github.com/settings/tokens
2. Click "Generate new token" → "Generate new token (classic)"
3. Name it: `trend_prediction_token`
4. Select scopes:
   - ✓ repo
   - ✓ gist
5. Click "Generate token"
6. **Copy the token** (you won't see it again!)

### Use the Token

When git prompts for password, paste the token instead:
```
Username: your_github_username
Password: ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxx (your token)
```

To save token locally (optional):
```bash
# macOS/Linux
echo "https://YOUR_USERNAME:YOUR_TOKEN@github.com" >> ~/.git-credentials
git config --global credential.helper store

# Windows
git config --global credential.helper wincred
```

## Daily Workflow

After initial setup, your workflow is simple:

### Make Changes
```bash
# Edit your Python files
# ...
```

### Stage Changes
```bash
# Stage all changes
git add .

# Or specific files
git add main.py config.py
```

### Commit
```bash
# Commit with clear message
git commit -m "Update: Improve model accuracy"
```

### Push to GitHub
```bash
# Push to GitHub
git push
```

## Useful Git Commands

```bash
# Check status
git status

# See commit history
git log

# See what changed in last commit
git diff HEAD~1

# Undo last commit (keep files)
git reset --soft HEAD~1

# Undo last commit (lose files)
git reset --hard HEAD~1

# Create a branch
git checkout -b feature/new-feature

# Switch branches
git checkout main

# Merge branch into main
git merge feature/new-feature

# Delete branch
git branch -d feature/new-feature
```

## File Structure on GitHub

Your GitHub repo should look like:

```
trend_prediction_project/
├── .gitignore                 # Git ignore file
├── README.md                  # Main documentation
├── QUICKSTART.md             # Quick start guide
├── GITHUB_SETUP.md           # This file
├── main.py                    # Main pipeline
├── config.py                  # Configuration
├── examples.py               # Usage examples
├── generate_sample_data.py   # Sample data generator
├── requirements.txt          # Dependencies
├── LICENSE                   # License file
├── .github/                  # GitHub specific files (optional)
│   └── workflows/            # GitHub Actions (optional)
├── data/                     # (in .gitignore - not pushed)
│   └── sample_data.xlsx
├── models/                   # (in .gitignore - not pushed)
│   └── trend_prediction_model.pkl
├── predictions/              # (in .gitignore - not pushed)
│   ├── model_metrics.csv
│   └── next_predictions.csv
└── logs/                     # (in .gitignore - not pushed)
    └── trend_prediction.log
```

Note: `.gitignore` prevents pushing large files (models, data, logs)

## Add License

Adding a license to your project:

### Create LICENSE file

Create file named `LICENSE` (no extension):

```
MIT License

Copyright (c) 2024 Your Name

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

Then commit and push:
```bash
git add LICENSE
git commit -m "Add MIT License"
git push
```

## Add .gitignore

File `.gitignore` already created (tells Git what NOT to push)

If needed, update it:
```bash
# Already in your project, but verify contents:
# Should include:
# - __pycache__/
# - *.pyc
# - .env
# - /venv/
# - /data/
# - /models/
# - /logs/
# - /predictions/
```

## GitHub Features to Use

### Releases
```bash
# Tag a release
git tag -a v1.0.0 -m "Initial release"
git push origin v1.0.0

# Create release on GitHub website with release notes
```

### Issues
1. Go to your repo → Issues
2. Click "New Issue"
3. Report bugs or request features
4. Assign to yourself or others

### Pull Requests
For contributions from others:
1. Contributor forks your repo
2. Makes changes in their branch
3. Opens Pull Request
4. You review and merge

### README on GitHub

Your `README.md` is automatically shown on your repo home page.

Make sure it has:
- Clear project description
- Installation instructions
- Usage examples
- Configuration options
- Contributing guidelines
- License information

## Cloning Your Project on Another Machine

Once on GitHub, others (or you on another computer) can do:

```bash
git clone https://github.com/yourusername/trend_prediction_project.git
cd trend_prediction_project
pip install -r requirements.txt
python generate_sample_data.py
python main.py
```

## Troubleshooting

### "fatal: remote origin already exists"
```bash
git remote remove origin
# Then retry Step 3
```

### "failed to push some refs to origin"
```bash
# Your local is behind remote
git pull origin main
# Then push again
git push origin main
```

### "refused to merge unrelated histories"
```bash
git pull --allow-unrelated-histories origin main
git push origin main
```

### Authentication issues
- Use Personal Access Token (not password)
- Check token expiration date
- Regenerate token if needed

## GitHub Actions (Optional)

Automate testing when you push code. Create `.github/workflows/test.yml`:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.10'
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    - name: Run main script
      run: python main.py
```

Then commit:
```bash
git add .github/workflows/test.yml
git commit -m "Add GitHub Actions CI"
git push
```

## Best Practices

✅ **Do:**
- Write clear commit messages
- Push regularly (daily)
- Keep .gitignore updated
- Use meaningful branch names
- Review your code before pushing

❌ **Don't:**
- Push passwords or API keys
- Push large binary files (>100MB)
- Force push to main branch
- Commit incomplete code
- Use generic messages like "fix stuff"

## Share Your Project

After pushing to GitHub:

1. **Copy your repo URL** from GitHub
2. **Share it** on:
   - Portfolio/Resume
   - LinkedIn
   - GitHub profile
   - Stack Overflow
   - Job applications

Example URL: `https://github.com/yourusername/trend_prediction_project`

## Success! 🎉

Your project is now:
✅ Backed up on GitHub  
✅ Shareable with others  
✅ Version controlled  
✅ Available for collaborators  
✅ Ready for production  

## Next Steps

1. Add more documentation
2. Create GitHub Pages for docs: Settings → Pages
3. Add CI/CD with GitHub Actions
4. Set up collaborators (Settings → Collaborators)
5. Create GitHub Wiki for advanced docs

## Questions?

Check GitHub's docs: https://docs.github.com/

Good luck! 🚀
