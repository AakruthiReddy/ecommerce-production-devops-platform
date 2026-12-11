def test_get_products(client):
    response = client.get("/api/products/")

    assert response.status_code == 200

    products = response.json()

    assert isinstance(products, list)
    assert len(products) > 0

    assert "name" in products[0]
    assert "price" in products[0]