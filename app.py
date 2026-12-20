from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import Response
from pydantic import BaseModel, field_validator
from typing import Dict, Any, Optional, List
from datetime import datetime, timezone
import hashlib
import re

app = FastAPI(
    title="String Analyzer Service",
    description="A RESTful API service that analyzes strings and stores their computed properties",
    version="1.0.0"
)

# In-memory storage
strings_db: Dict[str, Dict[str, Any]] = {}


# Pydantic Models
class StringRequest(BaseModel):
    value: str
    
    @field_validator('value')
    @classmethod
    def value_must_be_string(cls, v):
        if not isinstance(v, str):
            raise ValueError('value must be a string')
        return v


class StringProperties(BaseModel):
    length: int
    is_palindrome: bool
    unique_characters: int
    word_count: int
    sha256_hash: str
    character_frequency_map: Dict[str, int]


class StringResponse(BaseModel):
    id: str
    value: str
    properties: StringProperties
    created_at: str


class StringListResponse(BaseModel):
    data: List[StringResponse]
    count: int
    filters_applied: Dict[str, Any]


class NaturalLanguageResponse(BaseModel):
    data: List[StringResponse]
    count: int
    interpreted_query: Dict[str, Any]


# Helper Functions
def compute_sha256(text: str) -> str:
    """Compute SHA-256 hash of a string."""
    return hashlib.sha256(text.encode()).hexdigest()


def analyze_string(value: str) -> StringProperties:
    """Analyze a string and return its properties."""
    # Length
    length = len(value)
    
    # Is palindrome (case-insensitive)
    cleaned = value.lower()
    is_palindrome = cleaned == cleaned[::-1]
    
    # Unique characters
    unique_characters = len(set(value))
    
    # Word count
    word_count = len(value.split())
    
    # SHA-256 hash
    sha256_hash = compute_sha256(value)
    
    # Character frequency map
    character_frequency_map = {}
    for char in value:
        character_frequency_map[char] = character_frequency_map.get(char, 0) + 1
    
    return StringProperties(
        length=length,
        is_palindrome=is_palindrome,
        unique_characters=unique_characters,
        word_count=word_count,
        sha256_hash=sha256_hash,
        character_frequency_map=character_frequency_map
    )


def parse_natural_language_query(query: str) -> Dict[str, Any]:
    """Parse natural language query into filters."""
    query_lower = query.lower()
    filters = {}
    
    # Palindrome detection
    if "palindrom" in query_lower:
        filters["is_palindrome"] = True
    
    # Word count detection
    if "single word" in query_lower:
        filters["word_count"] = 1
    elif "two word" in query_lower or "2 word" in query_lower:
        filters["word_count"] = 2
    
    # Length detection
    length_match = re.search(r'longer than (\d+)', query_lower)
    if length_match:
        filters["min_length"] = int(length_match.group(1)) + 1
    
    shorter_match = re.search(r'shorter than (\d+)', query_lower)
    if shorter_match:
        filters["max_length"] = int(shorter_match.group(1)) - 1
    
    # Character contains detection
    letter_match = re.search(r'contain(?:ing|s)? (?:the )?letter ([a-z])', query_lower)
    if letter_match:
        filters["contains_character"] = letter_match.group(1)
    
    # First vowel (a)
    if "first vowel" in query_lower:
        filters["contains_character"] = "a"
    
    return filters


def apply_filters(strings_list: List[Dict[str, Any]], filters: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Apply filters to a list of string records."""
    filtered = strings_list
    
    for key, value in filters.items():
        if key == "is_palindrome":
            filtered = [s for s in filtered if s["properties"]["is_palindrome"] == value]
        elif key == "min_length":
            filtered = [s for s in filtered if s["properties"]["length"] >= value]
        elif key == "max_length":
            filtered = [s for s in filtered if s["properties"]["length"] <= value]
        elif key == "word_count":
            filtered = [s for s in filtered if s["properties"]["word_count"] == value]
        elif key == "contains_character":
            filtered = [s for s in filtered if value in s["value"]]
    
    return filtered


# API Endpoints
@app.get("/", tags=["Health Check"])
async def root():
    """Health check endpoint."""
    return {
        "message": "String Analyzer Service",
        "status": "running",
        "docs": "/docs",
        "endpoints": [
            "POST /strings",
            "GET /strings/{string_value}",
            "GET /strings",
            "GET /strings/filter-by-natural-language",
            "DELETE /strings/{string_value}"
        ]
    }


@app.post("/strings", response_model=StringResponse, status_code=201, tags=["Strings"])
async def create_string(request: StringRequest):
    """
    Create/Analyze a new string.
    
    - Computes various properties of the string
    - Stores the string with its properties
    - Returns 409 if string already exists
    """
    value = request.value
    
    # Check if string already exists
    if value in strings_db:
        raise HTTPException(
            status_code=409,
            detail="String already exists in the system"
        )
    
    # Analyze string
    properties = analyze_string(value)
    sha256_hash = properties.sha256_hash
    
    # Store in database
    record = {
        "id": sha256_hash,
        "value": value,
        "properties": properties.model_dump(),
        "created_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    }
    
    strings_db[value] = record
    
    return record


@app.get("/strings/filter-by-natural-language", response_model=NaturalLanguageResponse, tags=["Strings"])
async def filter_by_natural_language(query: str = Query(..., description="Natural language query")):
    """
    Filter strings using natural language query.
    
    Example queries:
    - "all single word palindromic strings"
    - "strings longer than 10 characters"
    - "strings containing the letter z"
    """
    if not query:
        raise HTTPException(
            status_code=400,
            detail="Missing 'query' parameter"
        )
    
    # Parse natural language query
    try:
        filters = parse_natural_language_query(query)
        
        if not filters:
            raise HTTPException(
                status_code=400,
                detail="Unable to parse natural language query"
            )
        
        # Get all strings
        all_strings = list(strings_db.values())
        
        # Apply filters
        filtered_strings = apply_filters(all_strings, filters)
        
        return {
            "data": filtered_strings,
            "count": len(filtered_strings),
            "interpreted_query": {
                "original": query,
                "parsed_filters": filters
            }
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail="Unable to parse natural language query"
        )


@app.get("/strings", response_model=StringListResponse, tags=["Strings"])
async def get_all_strings(
    is_palindrome: Optional[bool] = Query(None, description="Filter by palindrome status"),
    min_length: Optional[int] = Query(None, description="Minimum string length"),
    max_length: Optional[int] = Query(None, description="Maximum string length"),
    word_count: Optional[int] = Query(None, description="Exact word count"),
    contains_character: Optional[str] = Query(None, description="Single character to search for")
):
    """
    Get all strings with optional filtering.
    
    Supports multiple filter parameters:
    - is_palindrome: boolean
    - min_length: integer
    - max_length: integer
    - word_count: integer
    - contains_character: single character
    """
    filters = {}
    
    if is_palindrome is not None:
        filters['is_palindrome'] = is_palindrome
    if min_length is not None:
        filters['min_length'] = min_length
    if max_length is not None:
        filters['max_length'] = max_length
    if word_count is not None:
        filters['word_count'] = word_count
    if contains_character is not None:
        filters['contains_character'] = contains_character
    
    # Get all strings
    all_strings = list(strings_db.values())
    
    # Apply filters
    filtered_strings = apply_filters(all_strings, filters)
    
    return {
        "data": filtered_strings,
        "count": len(filtered_strings),
        "filters_applied": filters
    }


@app.get("/strings/{string_value}", response_model=StringResponse, tags=["Strings"])
async def get_string(string_value: str):
    """
    Get a specific string by its value.
    
    - Returns 404 if string does not exist
    """
    if string_value not in strings_db:
        raise HTTPException(
            status_code=404,
            detail="String does not exist in the system"
        )
    
    return strings_db[string_value]


@app.delete("/strings/{string_value}", status_code=204, tags=["Strings"])
async def delete_string(string_value: str):
    """
    Delete a string.
    
    - Returns 204 on success (no content)
    - Returns 404 if string does not exist
    """
    if string_value not in strings_db:
        raise HTTPException(
            status_code=404,
            detail="String does not exist in the system"
        )
    
    del strings_db[string_value]
    
    return Response(status_code=204)


if __name__ == "__main__":
    import uvicorn
    import os
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)