from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app

REPLENISHMENT_CONTEXT = {
    "workflow": "replenishment",
    "sales_history": [{"sku": "MILK-500", "quantity": quantity} for quantity in [30, 32, 35, 38, 42, 45, 50]],
    "weather": {"demand_factor": 1.05},
    "quantity_on_hand": 22.0,
    "safety_stock": 15.0,
    "reorder_point": 40.0,
    "lead_time_days": 1,
    "suppliers": [{"id": "sup-dairy", "name": "City Dairy Distributors", "rating": 4.6, "lead_time_days": 1}],
    "product": {"id": "prod-milk", "cost": 24.0},
    "price": 28.0,
    "cost": 24.0,
    "cash_available": 10000.0,
}


def test_list_agents_returns_all_agent_cards() -> None:
    with TestClient(app) as client:
        response = client.get("/api/agents")
    assert response.status_code == 200
    cards = response.json()
    assert len(cards) == 8
    assert {card["name"] for card in cards} >= {"store_manager", "demand_forecast", "inventory"}


def test_seeded_inventory_is_visible() -> None:
    with TestClient(app) as client:
        response = client.get("/api/inventory")
    assert response.status_code == 200
    rows = response.json()
    assert len(rows) >= 5
    assert all(row["store_id"] == "default-store" for row in rows)


def test_trigger_replenishment_workflow_returns_purchase_order() -> None:
    with TestClient(app) as client:
        response = client.post(
            "/api/agents",
            json={"agent_id": "store_manager", "task": "replenish milk", "context": REPLENISHMENT_CONTEXT},
        )
    assert response.status_code == 200
    body = response.json()
    assert body["workflow"] == "replenishment"
    result = body["result"]
    assert result["reorder_quantity"] > 0
    assert result["purchase_order"]["total_cost"] > 0
    assert result["approval"]["approved"] is True


def test_trigger_single_agent_and_unknown_agent() -> None:
    with TestClient(app) as client:
        ok_response = client.post(
            "/api/agents",
            json={
                "agent_id": "demand_forecast",
                "task": "forecast milk",
                "context": {"sales_history": [{"sku": "MILK-500", "quantity": 40}]},
            },
        )
        missing_response = client.post("/api/agents", json={"agent_id": "nonexistent", "task": "noop"})
    assert ok_response.status_code == 200
    assert ok_response.json()["decision"]["agent_name"] == "demand_forecast"
    assert missing_response.status_code == 404


def test_agent_conversations_endpoint_returns_history() -> None:
    with TestClient(app) as client:
        response = client.get("/api/agents/store_manager/conversations")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_decision_submit_and_review_flow() -> None:
    with TestClient(app) as client:
        create_response = client.post(
            "/api/decisions",
            json={
                "title": "Approve milk PO",
                "description": "Reorder 34 units of MILK-500 from City Dairy",
                "requested_by_agent": "procurement",
            },
        )
        assert create_response.status_code == 200
        decision_id = create_response.json()["id"]

        review_response = client.post(
            "/api/decisions",
            json={
                "decision_id": decision_id,
                "title": "Approve milk PO",
                "description": "Reorder 34 units of MILK-500 from City Dairy",
                "requested_by_agent": "procurement",
                "status": "approved",
                "approver": "owner",
            },
        )
        list_response = client.get("/api/decisions")

    assert review_response.status_code == 200
    assert review_response.json()["status"] == "approved"
    assert any(row["id"] == decision_id for row in list_response.json())


def test_order_creation_against_seeded_catalog() -> None:
    with TestClient(app) as client:
        response = client.post(
            "/api/orders",
            json={"sku": "MILK-500", "supplier_code": "SUP-DAIRY", "quantity": 34, "unit_cost": 24.0},
        )
        list_response = client.get("/api/orders")
        invalid_response = client.post(
            "/api/orders",
            json={"sku": "NOPE", "supplier_code": "NOPE", "quantity": 1, "unit_cost": 1.0},
        )
    assert response.status_code == 200
    assert response.json()["total_cost"] == 816.0
    assert any(row["order_number"] == response.json()["order_number"] for row in list_response.json())
    assert invalid_response.status_code == 400


def test_evaluations_recorded_after_agent_runs() -> None:
    with TestClient(app) as client:
        client.post(
            "/api/agents",
            json={"agent_id": "inventory", "task": "assess stock", "context": {"quantity_on_hand": 4.0, "forecast_units": 20.0}},
        )
        response = client.get("/api/evaluations")
    assert response.status_code == 200
    evaluations = response.json()
    assert any(row["agent_name"] == "inventory" for row in evaluations)


def test_knowledge_endpoint_returns_neighbors_shape() -> None:
    with TestClient(app) as client:
        response = client.get("/api/knowledge", params={"entity_id": "prod-milk"})
    assert response.status_code == 200
    assert response.json() == {"entity_id": "prod-milk", "neighbors": []}


def test_inventory_upsert_creates_product_and_position() -> None:
    with TestClient(app) as client:
        response = client.post(
            "/api/inventory",
            json={
                "sku": "CURD-200",
                "name": "Curd Cup 200g",
                "quantity_on_hand": 30.0,
                "safety_stock": 8.0,
                "reorder_point": 12.0,
                "forecast_daily_demand": 9.0,
            },
        )
        missing_response = client.post("/api/inventory", json={"quantity_on_hand": 1.0})
    assert response.status_code == 200
    assert response.json()["quantity_on_hand"] == 30.0
    assert missing_response.status_code == 400
