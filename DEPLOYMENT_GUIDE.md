# PythonAnywhere Deployment Guide for FastAPI

This guide walks you through deploying the String Analyzer Service to PythonAnywhere.

## Prerequisites

- A PythonAnywhere account (free tier works fine)
- Your code pushed to GitHub
- Basic knowledge of terminal commands

---

## Step 1: Sign Up on PythonAnywhere

1. Go to [https://www.pythonanywhere.com](https://www.pythonanywhere.com)
2. Click **"Pricing & signup"**
3. Choose **"Create a Beginner account"** (free)
4. Complete registration and verify your email
5. Log in to your dashboard

---

## Step 2: Open a Bash Console

1. From your PythonAnywhere dashboard, click the **"Consoles"** tab
2. Under "Start a new console", click **"Bash"**
3. A terminal will open in your browser

---

## Step 3: Clone Your Repository

In the Bash console, run:

```bash
git clone https://github.com/YOUR_USERNAME/string-analyzer-service.git
cd string-analyzer-service
```

Replace `YOUR_USERNAME` with your actual GitHub username.

---

## Step 4: Create and Configure Virtual Environment

```bash
# Create virtual environment
mkvirtualenv --python=/usr/bin/python3.10 stringanalyzer

# The environment will be automatically activated
# You should see (stringanalyzer) at the start of your prompt

# Install dependencies
pip install -r requirements.txt
```

**Important**: Note the full path to your virtual environment. It will be something like:
```
/home/YOUR_USERNAME/.virtualenvs/stringanalyzer
```

---

## Step 5: Create a Web App

1. Go to the **"Web"** tab in your PythonAnywhere dashboard
2. Click **"Add a new web app"**
3. Click **"Next"** on the domain name screen
4. Select **"Manual configuration"** (do NOT select Flask/Django)
5. Select **"Python 3.10"**
6. Click **"Next"** to create the app

---

## Step 6: Configure WSGI File

1. On the Web tab, scroll down to the **"Code"** section
2. Click on the **WSGI configuration file** link
   - It will look like: `/var/www/YOUR_USERNAME_pythonanywhere_com_wsgi.py`
3. **Delete ALL existing content** in the file
4. Replace it with this code (update `YOUR_USERNAME`):

```python
import sys
import os

# Add your project directory to sys.path
project_home = '/home/YOUR_USERNAME/string-analyzer-service'
if project_home not in sys.path:
    sys.path = [project_home] + sys.path

# Import FastAPI app
from app import app as application
```

5. Click **"Save"** (top right)

---

## Step 7: Configure Virtual Environment

1. Still on the Web tab, find the **"Virtualenv"** section
2. Click the **"Enter path to a virtualenv"** link
3. Enter (replace YOUR_USERNAME):
   ```
   /home/YOUR_USERNAME/.virtualenvs/stringanalyzer
   ```
4. Click the **checkmark** to save

---

## Step 8: Reload Your Web App

1. Scroll to the top of the Web tab
2. Click the big green **"Reload YOUR_USERNAME.pythonanywhere.com"** button
3. Wait 5-10 seconds for the reload to complete

---

## Step 9: Test Your API

Your API is now live! Test it:

**Base URL:**
```
https://YOUR_USERNAME.pythonanywhere.com
```

**Test in browser:**
1. Visit: `https://YOUR_USERNAME.pythonanywhere.com`
2. You should see the health check response
3. Visit: `https://YOUR_USERNAME.pythonanywhere.com/docs`
4. You should see the beautiful FastAPI interactive documentation!

**Test with curl:**
```bash
# Health check
curl https://YOUR_USERNAME.pythonanywhere.com/

# Create a string
curl -X POST https://YOUR_USERNAME.pythonanywhere.com/strings \
  -H "Content-Type: application/json" \
  -d '{"value": "racecar"}'

# Get the string
curl https://YOUR_USERNAME.pythonanywhere.com/strings/racecar
```

---

## Step 10: Submit to Thanos Bot

1. Go to your Slack workspace
2. Navigate to the **#stage-1-backend** channel
3. Type and send: `/stage-one-backend`
4. Fill in the form:
   - **API Base URL**: `https://YOUR_USERNAME.pythonanywhere.com`
   - **GitHub Repo**: `https://github.com/YOUR_USERNAME/string-analyzer-service`
   - **Your Full Name**: Your name
   - **Your Email**: Your email

5. Submit and wait for Thanos bot's response!

---

## Troubleshooting

### Error: "Something went wrong"

1. Check the **Error log** on the Web tab
2. Common issues:
   - Wrong path in WSGI file
   - Virtual environment path incorrect
   - Dependencies not installed

### Error: 404 Not Found

1. Make sure you reloaded the web app
2. Check that the WSGI file has the correct project path
3. Verify the virtual environment path is correct

### Error: ImportError

1. Make sure you're in the right directory:
   ```bash
   cd string-analyzer-service
   ```
2. Reinstall dependencies:
   ```bash
   workon stringanalyzer
   pip install -r requirements.txt
   ```
3. Reload the web app

### Check Logs

To view detailed error logs:
1. Go to the **Web** tab
2. Scroll to **"Log files"** section
3. Click on:
   - **Error log**: Shows Python errors
   - **Server log**: Shows server startup issues
   - **Access log**: Shows incoming requests

### Fix: Update Your Code

If you make changes to your code:

```bash
# In PythonAnywhere Bash console
cd string-analyzer-service
git pull origin main

# Reload the web app from the Web tab
```

---

## Verification Checklist

Before submitting to Thanos bot, verify:

- [ ] `https://YOUR_USERNAME.pythonanywhere.com/` returns health check
- [ ] `https://YOUR_USERNAME.pythonanywhere.com/docs` shows API documentation
- [ ] POST request creates a string successfully
- [ ] GET request retrieves a string successfully
- [ ] DELETE request removes a string successfully
- [ ] Filters work correctly
- [ ] Natural language query works
- [ ] Error responses return correct status codes

---

## Testing Script

Update `test_api.py` with your PythonAnywhere URL:

```python
BASE_URL = "https://YOUR_USERNAME.pythonanywhere.com"
```

Then run locally:
```bash
python test_api.py
```

---

## Tips

1. **Free Account Limitations**:
   - App sleeps after inactivity (wakes on first request)
   - Limited CPU time per day
   - Your URL will be: `YOUR_USERNAME.pythonanywhere.com`

2. **Updating Code**:
   - Push changes to GitHub
   - Pull changes in PythonAnywhere Bash console
   - Reload the web app

3. **Viewing API Docs**:
   - Always use `/docs` to showcase your API
   - It's interactive and looks professional!

4. **Debugging**:
   - Always check the error log first
   - Use `print()` statements in your code
   - They'll appear in the error log

---

## Need Help?

- **PythonAnywhere Help**: [https://help.pythonanywhere.com](https://help.pythonanywhere.com)
- **FastAPI Docs**: [https://fastapi.tiangolo.com](https://fastapi.tiangolo.com)
- **Check your logs** on the Web tab for specific errors

---

Good luck! 🚀