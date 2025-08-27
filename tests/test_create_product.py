def test_create_product_ok(client):
    payload = {"name": "Celular", "description": "Novo", "price": 5999.99}
    r = client.post("/products", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["name"] == "Celular"
    assert float(data["price"]) == 5999.99
    assert "id" in data

def test_create_invalid_body(client):
    payload = {"name": "", "price": -10}
    r = client.post("/products", json=payload)
    assert r.status_code == 422  # validation error from pydantic
