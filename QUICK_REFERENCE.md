# Quick Reference Guide

## Local Development Commands

### Setup (First Time Only)
```bash
# Create virtual environment
python -m venv venv

# Activate (Mac/Linux)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Run Server
```bash
# Method 1: Direct Python
python app.py

# Method 2: Uvicorn with auto-reload (recommended for development)
uvicorn app:app --reload

# Method 3: Use the startup script (Mac/Linux)
chmod +x run.sh
./run.sh

# Method 3: Use the startup script (Windows)
run.bat
```

### Test API
```bash
# Run test suite
python test_api.py

# Quick manual tests
curl http://localhost:8000/
curl -X POST http://localhost:8000/strings -H "Content-Type: application/json" -d '{"value":"test"}'
```

### View API Docs
- Interactive Docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## Git Commands

```bash
# Initialize repo
git init
git add .
git commit -m "Initial commit"

# Connect to GitHub
git remote add origin https://github.com/USERNAME/string-analyzer-service.git
git branch -M main
git push -u origin main

# Update after changes
git add .
git commit -m "Description of changes"
git push origin main
```

---

## PythonAnywhere Commands

### In Bash Console
```bash
# Clone repository
git clone https://github.com/USERNAME/string-analyzer-service.git
cd string-analyzer-service

# Create virtual environment
mkvirtualenv --python=/usr/bin/python3.10 stringanalyzer

# Install dependencies
pip install -r requirements.txt

# Update code from GitHub
git pull origin main

# Check virtual environment location
which python
# Output: /home/USERNAME/.virtualenvs/stringanalyzer/bin/python
```

### WSGI Configuration File Content
```python
import sys
import os

project_home = '/home/YOUR_USERNAME/string-analyzer-service'
if project_home not in sys.path:
    sys.path = [project_home] + sys.path

from app import app as application
```

### Virtual Environment Path
```
/home/YOUR_USERNAME/.virtualenvs/stringanalyzer
```

---

## API Endpoint Quick Reference

### Base URL (Local)
```
http://localhost:8000
```

### Base URL (PythonAnywhere)
```
https://YOUR_USERNAME.pythonanywhere.com
```

### Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| GET | `/docs` | Interactive API docs |
| POST | `/strings` | Create/analyze string |
| GET | `/strings/{value}` | Get specific string |
| GET | `/strings` | Get all strings (with filters) |
| GET | `/strings/filter-by-natural-language` | Natural language query |
| DELETE | `/strings/{value}` | Delete string |

### Query Parameters for GET /strings
- `is_palindrome` (boolean): true/false
- `min_length` (integer): minimum length
- `max_length` (integer): maximum length
- `word_count` (integer): exact word count
- `contains_character` (string): single character

---

## cURL Examples

```bash
# Create string
curl -X POST http://localhost:8000/strings \
  -H "Content-Type: application/json" \
  -d '{"value": "racecar"}'

# Get string
curl http://localhost:8000/strings/racecar

# Get all strings
curl http://localhost:8000/strings

# Filter palindromes
curl "http://localhost:8000/strings?is_palindrome=true"

# Multiple filters
curl "http://localhost:8000/strings?is_palindrome=true&word_count=1"

# Natural language query
curl "http://localhost:8000/strings/filter-by-natural-language?query=palindromic%20strings"

# Delete string
curl -X DELETE http://localhost:8000/strings/racecar
```

---

## Expected Status Codes

| Code | Meaning | When |
|------|---------|------|
| 200 | OK | Successful GET request |
| 201 | Created | Successful POST (string created) |
| 204 | No Content | Successful DELETE |
| 400 | Bad Request | Missing/invalid query parameters |
| 404 | Not Found | String doesn't exist |
| 409 | Conflict | String already exists |
| 422 | Unprocessable Entity | Invalid data type for value |

---

## Debugging

### Check if server is running
```bash
curl http://localhost:8000/
```

### View logs (PythonAnywhere)
1. Go to Web tab
2. Check "Log files" section:
   - Error log
   - Server log
   - Access log

### Common Issues

**"Connection refused"**
- Server not running
- Wrong port (should be 8000 for local)

**"Module not found"**
- Virtual environment not activated
- Dependencies not installed
- Run: `pip install -r requirements.txt`

**"404 Not Found" on PythonAnywhere**
- WSGI file path incorrect
- Web app not reloaded
- Check error log

---

## File Checklist

Essential files for the project:
- [ ] `app.py` - Main application
- [ ] `requirements.txt` - Dependencies
- [ ] `wsgi.py` - PythonAnywhere configuration
- [ ] `README.md` - Documentation
- [ ] `.gitignore` - Git ignore file
- [ ] `test_api.py` - Test script
- [ ] `Procfile` - For Heroku/Railway (optional)

---

## Submission Checklist

Before submitting to Thanos bot:
- [ ] Code tested locally
- [ ] All tests pass
- [ ] Code pushed to GitHub
- [ ] Deployed to PythonAnywhere
- [ ] Can access: `https://USERNAME.pythonanywhere.com/`
- [ ] Can access: `https://USERNAME.pythonanywhere.com/docs`
- [ ] All endpoints working correctly
- [ ] Error codes correct (409, 404, 422, etc.)

---

## Thanos Bot Submission

```
Command: /stage-one-backend

Required info:
- API Base URL: https://YOUR_USERNAME.pythonanywhere.com
- GitHub Repo: https://github.com/YOUR_USERNAME/string-analyzer-service
- Full Name: Your Name
- Email: your.email@example.com
```

---

## Quick Test Sequence

```bash
# 1. Create strings
curl -X POST $BASE_URL/strings -H "Content-Type: application/json" -d '{"value":"racecar"}'
curl -X POST $BASE_URL/strings -H "Content-Type: application/json" -d '{"value":"hello world"}'
curl -X POST $BASE_URL/strings -H "Content-Type: application/json" -d '{"value":"level"}'

# 2. Get all
curl $BASE_URL/strings

# 3. Filter palindromes
curl "$BASE_URL/strings?is_palindrome=true"

# 4. Natural language
curl "$BASE_URL/strings/filter-by-natural-language?query=single%20word%20palindromic%20strings"

# 5. Delete
curl -X DELETE $BASE_URL/strings/level

# 6. Verify deletion (should return 404)
curl $BASE_URL/strings/level
```

Where `$BASE_URL` is:
- Local: `http://localhost:8000`
- PythonAnywhere: `https://YOUR_USERNAME.pythonanywhere.com`