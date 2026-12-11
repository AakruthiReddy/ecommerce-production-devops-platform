
def register_and_login(client):
    client.post(
        "/api/auth/register",
        json={
            "full_name": "Cart Test User",
            "email": "carttest@example.com",
            "password": "CartPassword123!",
        },
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "carttest@example.com",
            "password": "CartPassword123!",
        },
    )

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


def test_add_product_to_cart(client):
    headers = register_and_login(client)

    response = client.post(
        "/api/cart/?product_id=1&quantity=2",
        headers=headers,
    )

    assert response.status_code == 201
    assert response.json()["quantity"] == 2


def test_get_cart(client):
    headers = register_and_login(client)

    client.post(
        "/api/cart/?product_id=1&quantity=2",
        headers=headers,
    )

    response = client.get("/api/cart/", headers=headers)

    assert response.status_code == 200

    data = response.json()

    assert len(data["items"]) == 1
    assert data["items"][0]["quantity"] == 2
    assert data["total"] == 99.98


def test_update_cart_quantity(client):
    headers = register_and_login(client)

    add_response = client.post(
        "/api/cart/?product_id=1&quantity=2",
        headers=headers,
    )

    item_id = add_response.json()["cart_item_id"]

    response = client.put(
        f"/api/cart/{item_id}?quantity=3",
        headers=headers,
    )

    assert response.status_code == 200
    assert response.json()["quantity"] == 3


def test_remove_cart_item(client):
    headers = register_and_login(client)

    add_response = client.post(
        "/api/cart/?product_id=1&quantity=2",
        headers=headers,
    )

    item_id = add_response.json()["cart_item_id"]

    response = client.delete(
        f"/api/cart/{item_id}",
        headers=headers,
    )

    assert response.status_code == 200

    cart_response = client.get("/api/cart/", headers=headers)

    assert cart_response.json()["items"] == []
    assert cart_response.json()["total"] == 0


def test_cart_requires_authentication(client):
    response = client.get("/api/cart/")

    assert response.status_code == 401
