import requests
import json

# Change this to your deployed URL or use localhost for local testing
BASE_URL = "http://localhost:8000"

def test_health_check():
    """Test the health check endpoint."""
    print("\n0. Testing Health Check (GET /)")
    print("-" * 50)
    
    response = requests.get(BASE_URL)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Service: {data['message']}")
        print(f"Status: {data['status']}")
    else:
        print(f"Error: {response.text}")

def test_create_string():
    """Test creating a new string."""
    print("\n1. Testing POST /strings (Create String)")
    print("-" * 50)
    
    test_strings = ["racecar", "hello world", "level", "python", "madam"]
    
    for string_value in test_strings:
        response = requests.post(
            f"{BASE_URL}/strings",
            json={"value": string_value},
            headers={"Content-Type": "application/json"}
        )
        
        print(f"\nCreating: '{string_value}'")
        print(f"Status: {response.status_code}")
        if response.status_code in [200, 201]:
            data = response.json()
            print(f"ID: {data['id'][:16]}...")
            print(f"Is Palindrome: {data['properties']['is_palindrome']}")
            print(f"Length: {data['properties']['length']}")
            print(f"Word Count: {data['properties']['word_count']}")
        else:
            print(f"Error: {response.text}")

def test_duplicate_string():
    """Test creating a duplicate string (should return 409)."""
    print("\n2. Testing Duplicate String (409 Conflict)")
    print("-" * 50)
    
    response = requests.post(
        f"{BASE_URL}/strings",
        json={"value": "racecar"},
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code} (Expected: 409)")
    print(f"Response: {response.json()}")

def test_get_string():
    """Test getting a specific string."""
    print("\n3. Testing GET /strings/<string_value>")
    print("-" * 50)
    
    response = requests.get(f"{BASE_URL}/strings/racecar")
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Value: {data['value']}")
        print(f"Length: {data['properties']['length']}")
        print(f"Is Palindrome: {data['properties']['is_palindrome']}")
        print(f"Character Frequency: {data['properties']['character_frequency_map']}")
    else:
        print(f"Error: {response.text}")

def test_get_all_strings():
    """Test getting all strings."""
    print("\n4. Testing GET /strings (All Strings)")
    print("-" * 50)
    
    response = requests.get(f"{BASE_URL}/strings")
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total Count: {data['count']}")
        print(f"Strings: {[item['value'] for item in data['data']]}")

def test_filter_palindromes():
    """Test filtering palindromes."""
    print("\n5. Testing GET /strings?is_palindrome=true")
    print("-" * 50)
    
    response = requests.get(f"{BASE_URL}/strings?is_palindrome=true")
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Palindrome Count: {data['count']}")
        print(f"Palindromes: {[item['value'] for item in data['data']]}")
        print(f"Filters Applied: {data['filters_applied']}")

def test_filter_word_count():
    """Test filtering by word count."""
    print("\n6. Testing GET /strings?word_count=2")
    print("-" * 50)
    
    response = requests.get(f"{BASE_URL}/strings?word_count=2")
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Count: {data['count']}")
        print(f"Two-word Strings: {[item['value'] for item in data['data']]}")

def test_multiple_filters():
    """Test multiple filters combined."""
    print("\n7. Testing Multiple Filters (min_length=5&word_count=1)")
    print("-" * 50)
    
    response = requests.get(f"{BASE_URL}/strings?min_length=5&word_count=1")
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Count: {data['count']}")
        print(f"Results: {[item['value'] for item in data['data']]}")
        print(f"Filters Applied: {data['filters_applied']}")

def test_natural_language():
    """Test natural language filtering."""
    print("\n8. Testing Natural Language Query")
    print("-" * 50)
    
    queries = [
        "all single word palindromic strings",
        "strings containing the letter o",
        "palindromic strings"
    ]
    
    for query in queries:
        response = requests.get(
            f"{BASE_URL}/strings/filter-by-natural-language",
            params={"query": query}
        )
        
        print(f"\nQuery: '{query}'")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Parsed Filters: {data['interpreted_query']['parsed_filters']}")
            print(f"Results Count: {data['count']}")
            print(f"Results: {[item['value'] for item in data['data']]}")
        else:
            print(f"Error: {response.json()}")

def test_delete_string():
    """Test deleting a string."""
    print("\n9. Testing DELETE /strings/<string_value>")
    print("-" * 50)
    
    response = requests.delete(f"{BASE_URL}/strings/python")
    
    print(f"Status: {response.status_code} (Expected: 204)")
    if response.status_code == 204:
        print("Successfully deleted 'python'")
    else:
        print(f"Error: {response.text}")
    
    # Verify deletion
    response = requests.get(f"{BASE_URL}/strings/python")
    print(f"\nVerification - Status: {response.status_code} (Expected: 404)")

def test_invalid_requests():
    """Test invalid requests."""
    print("\n10. Testing Invalid Requests")
    print("-" * 50)
    
    # Missing value field
    print("\nTest: Missing 'value' field")
    response = requests.post(
        f"{BASE_URL}/strings",
        json={"text": "test"},
        headers={"Content-Type": "application/json"}
    )
    print(f"Status: {response.status_code} (Expected: 422)")
    print(f"Detail: {response.json()['detail']}")
    
    # Invalid data type
    print("\nTest: Invalid data type (number instead of string)")
    response = requests.post(
        f"{BASE_URL}/strings",
        json={"value": 12345},
        headers={"Content-Type": "application/json"}
    )
    print(f"Status: {response.status_code} (Expected: 422)")
    
    # Non-existent string
    print("\nTest: Get non-existent string")
    response = requests.get(f"{BASE_URL}/strings/nonexistent")
    print(f"Status: {response.status_code} (Expected: 404)")
    print(f"Detail: {response.json()['detail']}")

def test_api_docs():
    """Test API documentation endpoint."""
    print("\n11. Testing API Documentation")
    print("-" * 50)
    
    print(f"\nInteractive API Docs available at: {BASE_URL}/docs")
    print(f"ReDoc Documentation available at: {BASE_URL}/redoc")
    print("\nTry opening these URLs in your browser!")

def run_all_tests():
    """Run all tests."""
    print("=" * 50)
    print("FASTAPI STRING ANALYZER API TEST SUITE")
    print("=" * 50)
    
    try:
        # Check if server is running
        response = requests.get(BASE_URL)
        if response.status_code != 200:
            print(f"\nError: Server not responding at {BASE_URL}")
            return
        
        test_health_check()
        test_create_string()
        test_duplicate_string()
        test_get_string()
        test_get_all_strings()
        test_filter_palindromes()
        test_filter_word_count()
        test_multiple_filters()
        test_natural_language()
        test_delete_string()
        test_invalid_requests()
        test_api_docs()
        
        print("\n" + "=" * 50)
        print("ALL TESTS COMPLETED!")
        print("=" * 50)
        print(f"\n🎉 Visit {BASE_URL}/docs to see interactive API documentation!")
        
    except requests.exceptions.ConnectionError:
        print(f"\n❌ Error: Could not connect to {BASE_URL}")
        print("Make sure the server is running with: python app.py")
        print("Or with uvicorn: uvicorn app:app --reload")

if __name__ == "__main__":
    run_all_tests()