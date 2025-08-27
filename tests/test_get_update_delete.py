from app.models import Product
from datetime import datetime
import time

def test_get_update_delete_flow(client, monkeypatch):
    # create product
    payload = {"name": "Monitor", "description": "LCD", "price": 1200.0}
    r = client.post("/products", json=payload)
    assert r.status_code == 201
    prod = r.json()
    pid = prod["id"]

    # get ok
    r = client.get(f"/products/{pid}")
    assert r.status_code == 200
    assert r.json()["name"] == "Monitor"

    # update price and check updated_at changes
    old_updated = r.json()["updated_at"]
    r2 = client.patch(f"/products/{pid}", json={"price": 1300.0})
    assert r2.status_code == 200
    assert r2.json()["price"] == 1300.0
    assert r2.json()["updated_at"] != old_updated

    # patch non-existing -> 404
    r3 = client.patch("/products/nope", json={"price": 10})
    assert r3.status_code == 404

    # delete
    rd = client.delete(f"/products/{pid}")
    assert rd.status_code == 204
    # now get should 404
    r4 = client.get(f"/products/{pid}")
    assert r4.status_code == 404
