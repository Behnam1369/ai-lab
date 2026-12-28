from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_valid_text():
    response = client.post("/word-stats", json={"text": "Hello, Hello, Hello, How are you? What about you"})
    assert response.status_code == 200
    assert response.json() == {
        "word_count": 9,
        "unique_count": 6,
        "top_words": ["hello", "you", "how", "are", "what" ]
    }

def test_blank_text():
    response = client.post("/word-stats", json={"text": "   "})
    assert response.status_code == 422