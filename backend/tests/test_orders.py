
def register_and_login(client, email="ordertest@example.com"):
    client.post(
        "/api/auth/register",
        json={
            "full_name": "Order Test User",
            "email": email,
            "password": "OrderPassword123!",
        },
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": email,
            "password": "OrderPassword123!",
        },
    )

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


def add_product_to_cart(client, headers):
    return client.post(
        "/api/cart/?product_id=1&quantity=2",
        headers=headers,
    )


def test_place_order_successfully(client):
    headers = register_and_login(client)
    add_product_to_cart(client, headers)

    response = client.post(
        "/api/orders/",
        headers=headers,
    )

    assert response.status_code == 201

    data = response.json()

    assert data["message"] == "Order placed successfully"
    assert data["total_amount"] == 99.98
    assert data["status"] == "placed"
    assert len(data["items"]) == 1
    assert data["items"][0]["quantity"] == 2


def test_place_order_with_empty_cart(client):
    headers = register_and_login(client)

    response = client.post(
        "/api/orders/",
        headers=headers,
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Your cart is empty"


def test_order_clears_cart_after_checkout(client):
    headers = register_and_login(client)
    add_product_to_cart(client, headers)

    order_response = client.post(
        "/api/orders/",
        headers=headers,
    )

    assert order_response.status_code == 201

    cart_response = client.get(
        "/api/cart/",
        headers=headers,
    )

    assert cart_response.status_code == 200
    assert cart_response.json()["items"] == []
    assert cart_response.json()["total"] == 0


def test_get_order_history(client):
    headers = register_and_login(client)
    add_product_to_cart(client, headers)

    order_response = client.post(
        "/api/orders/",
        headers=headers,
    )

    order_id = order_response.json()["order_id"]

    response = client.get(
        "/api/orders/",
        headers=headers,
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["order_id"] == order_id


def test_get_order_details(client):
    headers = register_and_login(client)
    add_product_to_cart(client, headers)

    order_response = client.post(
        "/api/orders/",
        headers=headers,
    )

    order_id = order_response.json()["order_id"]

    response = client.get(
        f"/api/orders/{order_id}",
        headers=headers,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["order_id"] == order_id
    assert data["total_amount"] == 99.98
    assert len(data["items"]) == 1
    assert data["items"][0]["product_name"] == "Test Wireless Headphones"
    assert data["items"][0]["quantity"] == 2


def test_order_history_requires_authentication(client):
    response = client.get("/api/orders/")

    assert response.status_code == 401


def test_order_details_requires_authentication(client):
    response = client.get("/api/orders/1")

    assert response.status_code == 401


def test_user_cannot_access_another_users_order(client):
    first_user_headers = register_and_login(
        client,
        "firstuser@example.com",
    )

    add_product_to_cart(client, first_user_headers)

    order_response = client.post(
        "/api/orders/",
        headers=first_user_headers,
    )

    order_id = order_response.json()["order_id"]

    second_user_headers = register_and_login(
        client,
        "seconduser@example.com",
    )

    response = client.get(
        f"/api/orders/{order_id}",
        headers=second_user_headers,
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Order not found"
