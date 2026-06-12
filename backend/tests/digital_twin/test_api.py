from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app


def test_root_health_endpoint() -> None:
    with TestClient(app) as client:
        response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_digital_twin_health_endpoint() -> None:
    with TestClient(app) as client:
        response = client.get("/api/digital-twin/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "module": "digital_twin"}


def test_bootstrap_grocery_domain() -> None:
    with TestClient(app) as client:
        response = client.post("/api/digital-twin/domains/grocery/bootstrap")
    assert response.status_code == 200
    payload = response.json()
    assert payload["domain"] == "grocery"
    assert payload["status"] == "bootstrapped"


def test_domain_endpoints_list_and_reject_unknown_domain() -> None:
    with TestClient(app) as client:
        list_response = client.get("/api/digital-twin/domains")
        detail_response = client.get("/api/digital-twin/domains/grocery")
        missing_response = client.get("/api/digital-twin/domains/unknown")
        missing_bootstrap_response = client.post("/api/digital-twin/domains/unknown/bootstrap")

    assert list_response.status_code == 200
    assert any(domain["domain"] == "grocery" for domain in list_response.json())
    assert detail_response.status_code == 200
    assert detail_response.json()["domain"] == "grocery"
    assert missing_response.status_code == 404
    assert missing_bootstrap_response.status_code == 404


def test_ingestion_endpoints_register_source_and_ingest_events() -> None:
    with TestClient(app) as client:
        register_response = client.post(
            "/api/digital-twin/ingestion/sources",
            json={
                "source_name": "sales_feed",
                "records": [
                    {
                        "store_id": "store-1",
                        "event_type": "sale.occurred",
                        "entity_type": "sale",
                        "entity_id": "sale-1",
                        "payload": {"total": "12.50"},
                        "idempotency_key": "sale-1",
                    }
                ],
            },
        )
        sources_response = client.get("/api/digital-twin/ingestion/sources")
        ingest_response = client.post("/api/digital-twin/ingestion/sources/sales_feed/ingest")
        duplicate_response = client.post("/api/digital-twin/ingestion/sources/sales_feed/ingest")
        events_response = client.get("/api/digital-twin/events", params={"entity_id": "sale-1"})

    assert register_response.status_code == 200
    assert sources_response.json() == {"sources": ["sales_feed"]}
    assert ingest_response.status_code == 200
    assert ingest_response.json() == {"emitted": 1}
    assert duplicate_response.json() == {"emitted": 0}
    assert events_response.status_code == 200
    assert len(events_response.json()) == 1


def test_ingestion_endpoint_rejects_bad_or_unknown_sources() -> None:
    with TestClient(app) as client:
        unknown_response = client.post("/api/digital-twin/ingestion/sources/missing/ingest")
        client.post(
            "/api/digital-twin/ingestion/sources",
            json={"source_name": "bad_feed", "records": [{"store_id": "store-1"}]},
        )
        bad_record_response = client.post("/api/digital-twin/ingestion/sources/bad_feed/ingest")

    assert unknown_response.status_code == 400
    assert bad_record_response.status_code == 400


def test_event_and_state_endpoints() -> None:
    event = {
        "store_id": "store-1",
        "event_type": "inventory.adjusted",
        "entity_type": "inventory_item",
        "entity_id": "inv-1",
        "payload": {"delta": 5},
        "idempotency_key": "inv-1-adjustment",
    }

    with TestClient(app) as client:
        emit_response = client.post("/api/digital-twin/events", json=event)
        duplicate_response = client.post("/api/digital-twin/events", json=event)
        query_response = client.get("/api/digital-twin/events", params={"event_type": "inventory.adjusted"})
        state_response = client.get("/api/digital-twin/state")
        model_router_response = client.get("/api/model-router/health")

    assert emit_response.status_code == 200
    assert emit_response.json()["emitted"] is True
    assert duplicate_response.json()["emitted"] is False
    assert query_response.status_code == 200
    assert any(item["entity_id"] == "inv-1" for item in query_response.json())
    assert state_response.status_code == 200
    assert state_response.json()["products"] == {}
    assert model_router_response.json() == {"status": "not_configured", "module": "model_router"}
