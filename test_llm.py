from fastapi.testclient import TestClient
from main import app
import llm
import pytest
import requests

client = TestClient(app)

class FakeResponse:
    def __init__(self, status_code=200, json_body=None, text=""):
        self.status_code = status_code
        self._json = json_body
        self.text = text

    def json(self):
        if self._json is None:
            raise ValueError("not json")
        return self._json

@pytest.fixture
def fake_post(monkeypatch):
    "Replace requests.post inside the module under test."
    calls = []

    def _post(url, headers=None, json=None, timeout=None):
        calls.append({"url": url, "headers": headers, "json": json, "timeout": timeout})

        return FakeResponse(
            status_code=200,
            json_body={"choices": [{"message": {"content": "short summary"}}]},
        )

    monkeypatch.setattr(llm.requests, "post", _post)
    return calls

@pytest.fixture
def fake_post_empty_content(monkeypatch):
    "Replace requests.post inside the module under test."
    calls = []

    def _post(url, headers=None, json=None, timeout=None):
        calls.append({"url": url, "headers": headers, "json": json, "timeout": timeout})

        return FakeResponse(
            status_code=200,
            json_body={"choices": [{"message": {"content": "   "}}]},
        )

    monkeypatch.setattr(llm.requests, "post", _post)
    return calls

@pytest.fixture
def fake_post_unexpected(monkeypatch):
    "Replace requests.post inside the module under test."
    calls = []

    def _post(url, headers=None, json=None, timeout=None):
        calls.append({"url": url, "headers": headers, "json": json, "timeout": timeout})

        return FakeResponse(
            status_code=200,
            json_body={"choices": []},
        )

    monkeypatch.setattr(llm.requests, "post", _post)
    return calls

@pytest.fixture
def fake_post_timeout(monkeypatch):
    "Simulate the provider timing out."
    calls = []

    def _post(url, headers=None, json=None, timeout=None):
        calls.append({"url": url, "headers": headers, "json": json, "timeout": timeout})
        raise requests.Timeout("timed out")

    monkeypatch.setattr(llm.requests, "post", _post)
    return calls


def test_valid_text(fake_post):
    response = client.post("/summarize", json={"text": "We are going to play ice hokey, while the temperature is -20 degree."})
    assert response.status_code == 200
    assert response.json() == {"summary": "short summary"}

def test_empty_text(fake_post):
    response = client.post("/summarize", json={"text": "   "})
    assert response.status_code == 422
    assert fake_post == []

def test_empty_payload(fake_post):
    response = client.post("/summarize")
    assert response.status_code == 422
    assert fake_post == []    

def test_long_text(fake_post):
    response = client.post("/summarize", json={"text": "this is a very long text. It is even longer than the base model limit. So the API is expected to return a 422 error."})
    assert response.status_code == 422
    assert fake_post == []

def test_missing_choices(fake_post_unexpected):
    response = client.post("/summarize", json={"text": "Hi there"})
    assert response.status_code == 502

def test_timeout_returns_502(fake_post_timeout):
    response = client.post("/summarize", json={"text": "Hi there"})
    assert response.status_code == 502

def test_empty_content_502(fake_post_empty_content):
    response = client.post("/summarize", json={"text": "Hi there"})
    assert response.status_code == 502