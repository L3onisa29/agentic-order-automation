from __future__ import annotations

import pytest

from apps.orders.models import Order


@pytest.mark.django_db
def test_health_endpoint(client):
    response = client.get("/api/v1/health/")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


@pytest.mark.django_db
def test_order_create_and_evaluate_flow(client):
    create_response = client.post(
        "/api/v1/orders/",
        data={
            "customer_email": "buyer@example.com",
            "items": [{"sku": "SKU-100", "qty": 1}],
            "total_amount": "149.90",
        },
        content_type="application/json",
    )

    assert create_response.status_code == 201
    order_id = create_response.json()["id"]

    evaluate_response = client.post(f"/api/v1/orders/{order_id}/evaluate/")
    assert evaluate_response.status_code == 200
    assert evaluate_response.json()["decision"] == Order.STATUS_CONFIRMED
