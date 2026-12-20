# String Analyzer Service - Stage 1

A RESTful API service that analyzes strings and stores their computed properties.

## Features

- Analyze strings and compute properties (length, palindrome check, unique characters, etc.)
- Store analyzed strings with SHA-256 hashing for unique identification
- Filter strings by various criteria
- Natural language query support
- Full CRUD operations

## Tech Stack

- **Language**: Python 3.9+
- **Framework**: FastAPI
- **Server**: Uvicorn
- **Storage**: In-memory (dictionary-based)
- **Features**: Automatic API documentation, request validation, modern async support

## Setup Instructions

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

### Local Development

1. **Clone the repository**
   ```bash
   git clone https://github.com/yusuf-muibi/hng_stage1.git
   cd hng_stage1
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

   Or with uvicorn directly:
   ```bash
   uvicorn app:app --reload
   ```

   The server will start on `http://localhost:8000`

5. **View API Documentation**
   - Interactive docs: `http://localhost:8000/docs`
   - ReDoc: `http://localhost:8000/redoc`

### Running with Uvicorn (Production)

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

## API Endpoints

📚 **Full interactive documentation available at `/docs` when running the server!**

### 1. Create/Analyze String
```http
POST /strings
Content-Type: application/json

{
  "value": "hello world"
}
```

**Response (201 Created)**
```json
{
  "id": "sha256_hash",
  "value": "hello world",
  "properties": {
    "length": 11,
    "is_palindrome": false,
    "unique_characters": 8,
    "word_count": 2,
    "sha256_hash": "...",
    "character_frequency_map": {
      "h": 1,
      "e": 1,
      "l": 3,
      "o": 2,
      " ": 1,
      "w": 1,
      "r": 1,
      "d": 1
    }
  },
  "created_at": "2025-10-21T10:00:00Z"
}
```

### 2. Get Specific String
```http
GET /strings/{string_value}
```

### 3. Get All Strings with Filters
```http
GET /strings?is_palindrome=true&min_length=5&max_length=20&word_count=2&contains_character=a
```

### 4. Natural Language Filtering
```http
GET /strings/filter-by-natural-language?query=all%20single%20word%20palindromic%20strings
```

### 5. Delete String
```http
DELETE /strings/{string_value}
```

## Testing the API

### Using curl

**Create a string:**
```bash
curl -X POST http://localhost:8000/strings \
  -H "Content-Type: application/json" \
  -d '{"value": "racecar"}'
```

**Get a string:**
```bash
curl http://localhost:8000/strings/racecar
```

**Get all strings with filters:**
```bash
curl "http://localhost:8000/strings?is_palindrome=true"
```

**Natural language query:**
```bash
curl "http://localhost:8000/strings/filter-by-natural-language?query=all%20single%20word%20palindromic%20strings"
```

**Delete a string:**
```bash
curl -X DELETE http://localhost:8000/strings/racecar
```

**View Interactive Docs:**
Open `http://localhost:8000/docs` in your browser for a beautiful, interactive API documentation where you can test all endpoints!

## Deployment

### PythonAnywhere Deployment (Recommended)

1. **Sign up at [PythonAnywhere.com](https://www.pythonanywhere.com/)**
   - Free tier available (with some limitations)

2. **Open a Bash console** on PythonAnywhere

3. **Clone your repository**:
   ```bash
   git clone https://github.com/yusuf-muibi/hng_stage1.git
   cd hng_stage1
   ```

4. **Create a virtual environment**:
   ```bash
   mkvirtualenv --python=/usr/bin/python3.10 myenv
   ```

5. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

6. **Configure Web App**:
   - Go to the "Web" tab on PythonAnywhere dashboard
   - Click "Add a new web app"
   - Choose "Manual configuration" (not Django/Flask wizard)
   - Select Python 3.10
   - Click through the wizard

7. **Configure WSGI file**:
   - On the Web tab, click on the WSGI configuration file link
   - Delete all content and replace with the content from `wsgi.py`
   - Update `yourusername` to your actual PythonAnywhere username
   - Save the file

8. **Set Virtual Environment**:
   - On the Web tab, go to "Virtualenv" section
   - Enter: `/home/yourusername/.virtualenvs/myenv`

9. **Reload the web app**:
   - Click the green "Reload" button

10. **Your API will be available at**:
    - `https://yourusername.pythonanywhere.com`

### Alternative Platforms

- **Heroku**: Add `Procfile` and push to Heroku
- **AWS Elastic Beanstalk**: Package and deploy
- **PXXL App**: Follow their Python deployment guide

## Environment Variables

- `PORT`: Server port (default: 5000) - automatically set by most hosting platforms

## Project Structure

```
hng_stage1/
├── app.py                # API application
├── wsgi.py               # WSGI entry point for PythonAnywhere
├── tests/test_api.py     # Automated tests
├── requirements.txt      # Runtime dependencies
├── requirements-dev.txt  # Test dependencies
├── Procfile              # Process file for deployment
└── README.md
```

## Running the automated tests

```bash
pip install -r requirements-dev.txt
pytest
```

## Testing Examples

After starting the server, test these scenarios:

1. **Create palindromes:**
   ```bash
   curl -X POST http://localhost:8000/strings -H "Content-Type: application/json" -d '{"value": "racecar"}'
   curl -X POST http://localhost:8000/strings -H "Content-Type: application/json" -d '{"value": "level"}'
   curl -X POST http://localhost:8000/strings -H "Content-Type: application/json" -d '{"value": "hello world"}'
   ```

2. **Filter palindromes:**
   ```bash
   curl "http://localhost:8000/strings?is_palindrome=true"
   ```

3. **Natural language:**
   ```bash
   curl "http://localhost:8000/strings/filter-by-natural-language?query=single%20word%20palindromic%20strings"
   ```

4. **Or just visit the interactive docs:**
   ```
   http://localhost:8000/docs
   ```

## Error Handling

The API returns appropriate HTTP status codes:

- `200`: Success
- `201`: Created
- `204`: No Content (successful deletion)
- `400`: Bad Request
- `404`: Not Found
- `409`: Conflict (duplicate string)
- `422`: Unprocessable Entity

## Notes

- This implementation uses in-memory storage. Data will be lost on server restart.
- For production, consider using a database (PostgreSQL, MongoDB, etc.)
- The SHA-256 hash serves as a unique identifier for each string
- All timestamps are in UTC ISO 8601 format

## Author

[Your Name]

## License

MIT