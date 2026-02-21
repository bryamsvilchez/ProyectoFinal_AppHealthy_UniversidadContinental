import pytest
from httpx import AsyncClient
from src.main import app
from src.apis.dependencies import get_current_user

# Mock user data
MOCK_USER = {
    "profiles_id": "550e8400-e29b-41d4-a716-446655440000",
    "firebase_uid": "mock_uid_123",
    "prof_name": "Test User",
    "prof_email": "test@example.com",
    "prof_created_at": "2024-01-01T00:00:00Z"
}

async def override_get_current_user():
    return MOCK_USER

@pytest.mark.asyncio
async def test_get_me(client: AsyncClient):
    # Override the dependency
    app.dependency_overrides[get_current_user] = override_get_current_user
    
    response = await client.get("/users/me")
    
    # Clean up overrides
    app.dependency_overrides.clear()
    
    if response.status_code != 200:
        print(f"FAILED: {response.status_code} - {response.text}")
    
    assert response.status_code == 200
    data = response.json()
    assert data["firebase_uid"] == MOCK_USER["firebase_uid"]
    assert data["name"] == MOCK_USER["prof_name"]

