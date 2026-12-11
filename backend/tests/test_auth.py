
def test_register_user(client):
    response = client.post(
        "/api/auth/register",
        json={
            "full_name": "Test User",
            "email": "autotest@example.com",
            "password": "TestPassword123!",
        },
    )

    assert response.status_code == 201
    assert response.json()["email"] == "autotest@example.com"
    assert response.json()["full_name"] == "Test User"


def test_login_user(client):
    client.post(
        "/api/auth/register",
        json={
            "full_name": "Test User",
            "email": "autotest@example.com",
            "password": "TestPassword123!",
        },
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "autotest@example.com",
            "password": "TestPassword123!",
        },
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_wrong_password(client):
    client.post(
        "/api/auth/register",
        json={
            "full_name": "Test User",
            "email": "autotest@example.com",
            "password": "TestPassword123!",
        },
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "autotest@example.com",
            "password": "WrongPassword123!",
        },
    )

    assert response.status_code == 401


def test_profile_requires_authentication(client):
    response = client.get("/api/auth/me")

    assert response.status_code == 401


def test_authenticated_profile(client):
    client.post(
        "/api/auth/register",
        json={
            "full_name": "Test User",
            "email": "autotest@example.com",
            "password": "TestPassword123!",
        },
    )

    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "autotest@example.com",
            "password": "TestPassword123!",
        },
    )

    token = login_response.json()["access_token"]

    response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["email"] == "autotest@example.com"
    assert response.json()["full_name"] == "Test User"
