import hashlib

import pytest
from fastapi.testclient import TestClient

from app import app, strings_db

client = TestClient(app)


@pytest.fixture(autouse=True)
def empty_store():
    strings_db.clear()
    yield
    strings_db.clear()


def create(value):
    return client.post("/strings", json={"value": value})


def test_health_check():
    assert client.get("/").status_code == 200


def test_create_computes_properties():
    response = create("Racecar")
    assert response.status_code == 201
    body = response.json()
    props = body["properties"]
    assert body["id"] == hashlib.sha256(b"Racecar").hexdigest()
    assert props["length"] == 7
    assert props["is_palindrome"] is True
    assert props["word_count"] == 1
    assert props["unique_characters"] == 5
    assert props["character_frequency_map"]["r"] == 1
    assert props["character_frequency_map"]["a"] == 2


def test_word_count_and_non_palindrome():
    props = create("hello big world").json()["properties"]
    assert props["word_count"] == 3
    assert props["is_palindrome"] is False


def test_duplicate_returns_409():
    create("level")
    assert create("level").status_code == 409


def test_invalid_payloads_are_rejected():
    assert client.post("/strings", json={}).status_code == 422
    assert client.post("/strings", json={"value": 123}).status_code == 422


def test_get_and_delete():
    create("python")
    assert client.get("/strings/python").json()["value"] == "python"
    assert client.delete("/strings/python").status_code == 204
    assert client.get("/strings/python").status_code == 404
    assert client.delete("/strings/python").status_code == 404


def test_filters():
    for value in ["madam", "hello world", "level", "python"]:
        create(value)
    palindromes = client.get("/strings", params={"is_palindrome": True}).json()
    assert palindromes["count"] == 2
    two_words = client.get("/strings", params={"word_count": 2}).json()
    assert [s["value"] for s in two_words["data"]] == ["hello world"]
    long_ones = client.get("/strings", params={"min_length": 6}).json()
    assert {s["value"] for s in long_ones["data"]} == {"hello world", "python"}
    with_z = client.get("/strings", params={"contains_character": "p"}).json()
    assert [s["value"] for s in with_z["data"]] == ["python"]


def test_natural_language_query():
    for value in ["madam", "hello world", "level"]:
        create(value)
    response = client.get(
        "/strings/filter-by-natural-language",
        params={"query": "all single word palindromic strings"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 2
    assert body["interpreted_query"]["parsed_filters"] == {"is_palindrome": True, "word_count": 1}


def test_natural_language_query_that_cannot_be_parsed():
    response = client.get("/strings/filter-by-natural-language", params={"query": "banana"})
    assert response.status_code == 400
