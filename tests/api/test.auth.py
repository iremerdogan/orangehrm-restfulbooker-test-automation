import pytest
import json
from pathlib import Path
from config import BASE_URL, AUTH_ENDPOINT

def data_load():
    path = Path(__file__).parent / "data.json"
    with open(path) as f:
        return json.load(f)

def test_authentication(playwright):
    data = data_load()
    auth_context = playwright.request.new_context(base_url=BASE_URL)
    auth = auth_context.post(AUTH_ENDPOINT, data=data["auth"])
    assert auth.status == 200
    token = auth.json()["token"]
    assert token is not None
    print(f"✅ Token is obtained: {token}")
    auth_context.dispose()