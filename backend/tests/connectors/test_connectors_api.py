from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app

SAMPLE_CSV = "sku,quantity,unit_price\nMILK-500,4,28\nBREAD-WHT,2,45\nRICE-5KG,1,520\n"


def test_catalog_lists_all_connector_types() -> None:
    with TestClient(app) as client:
        response = client.get("/api/connectors/catalog")
    assert response.status_code == 200
    type_ids = {spec["type_id"] for spec in response.json()}
    assert type_ids == {"rest-api", "csv-upload", "sensor-stream", "sql-database"}


def test_demo_connectors_are_seeded_and_synced() -> None:
    with TestClient(app) as client:
        response = client.get("/api/connectors")
        activity = client.get("/api/connectors/activity")
    instances = response.json()
    assert len(instances) >= 2
    assert all(instance["status"] == "connected" for instance in instances)
    assert all(instance["last_sync_at"] is not None for instance in instances)
    assert len(activity.json()) > 0


def test_create_test_sync_and_delete_database_connector() -> None:
    with TestClient(app) as client:
        created = client.post(
            "/api/connectors",
            json={
                "type_id": "sql-database",
                "name": "ERP inventory",
                "config": {"engine": "postgresql", "host": "db.local", "database": "erp", "table": "inv", "password": "s3cret"},
            },
        )
        assert created.status_code == 201
        body = created.json()
        assert body["status"] == "connected"
        assert body["config"]["password"] == "••••••"  # secrets never round-trip

        connector_id = body["id"]
        test = client.post(f"/api/connectors/{connector_id}/test")
        assert test.json()["ok"] is True

        sync = client.post(f"/api/connectors/{connector_id}/sync")
        assert sync.json()["events_published"] > 0

        deleted = client.delete(f"/api/connectors/{connector_id}")
        assert deleted.status_code == 204
        assert client.post(f"/api/connectors/{connector_id}/sync").status_code == 404


def test_invalid_config_marks_connector_error() -> None:
    with TestClient(app) as client:
        created = client.post(
            "/api/connectors",
            json={"type_id": "rest-api", "name": "Bad POS", "config": {"base_url": "not-a-url"}},
        )
    assert created.status_code == 201
    assert created.json()["status"] == "error"


def test_unknown_connector_type_rejected() -> None:
    with TestClient(app) as client:
        response = client.post("/api/connectors", json={"type_id": "sap-odata", "name": "SAP", "config": {}})
    assert response.status_code == 400


def test_csv_upload_parses_and_publishes_sales_events() -> None:
    with TestClient(app) as client:
        response = client.post(
            "/api/connectors/upload",
            json={"name": "March sales export", "filename": "sales.csv", "content": SAMPLE_CSV},
        )
        assert response.status_code == 201
        body = response.json()
        assert body["rows_parsed"] == 3
        assert body["sync"]["events_published"] == 3
        assert body["connector"]["status"] == "connected"

        activity = client.get("/api/connectors/activity", params={"limit": 200}).json()
    csv_events = [event for event in activity if event["source"].startswith("connector:csv-upload")]
    assert len(csv_events) == 3
    assert all(event["event_type"] == "sale.recorded" for event in csv_events)


def test_sensor_sync_emits_readings() -> None:
    with TestClient(app) as client:
        instances = client.get("/api/connectors").json()
        sensor = next(instance for instance in instances if instance["type_id"] == "sensor-stream")
        sync = client.post(f"/api/connectors/{sensor['id']}/sync").json()
        assert sync["events_published"] == 10

        activity = client.get("/api/connectors/activity", params={"limit": 200}).json()
    readings = [event for event in activity if event["event_type"] == "sensor.temperature.reading"]
    assert len(readings) >= 10
    assert all("value" in event["payload"] for event in readings)
