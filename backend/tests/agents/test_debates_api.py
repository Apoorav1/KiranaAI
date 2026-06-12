from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app


def test_debate_api_lifecycle_and_festival_plan() -> None:
    with TestClient(app) as client:
        start_response = client.post(
            "/api/debates",
            json={
                "topic": "weekend stock plan",
                "participants": ["store_manager", "inventory"],
                "body": "proposing weekend stock review",
            },
        )
        assert start_response.status_code == 200
        session_id = start_response.json()["session_id"]

        advance_response = client.post(
            f"/api/debates/{session_id}/advance",
            json={"sender": "inventory", "body": "challenging assumptions on weekend demand"},
        )
        assert advance_response.status_code == 200
        assert advance_response.json()["stage"] == "challenge"

        missing_response = client.post("/api/debates/missing/advance", json={"sender": "x", "body": "y"})
        assert missing_response.status_code == 404
        assert client.get("/api/debates/missing").status_code == 404

        festival_response = client.post("/api/debates/festival-plan", json={"festival": "Diwali", "product_sku": "MILK-500"})
        assert festival_response.status_code == 200
        body = festival_response.json()
        assert body["debate"]["approved"] is True
        assert body["plan"]["supplier_options"][0]["supplier_code"] == "SUP-DAIRY"
        assert body["decision_id"]

        list_response = client.get("/api/debates")
        assert list_response.status_code == 200
        sessions = list_response.json()
        assert {session["session_id"] for session in sessions} >= {session_id, body["debate"]["session_id"]}

        transcript_response = client.get(f"/api/debates/{body['debate']['session_id']}")
        assert transcript_response.status_code == 200
        assert len(transcript_response.json()["transcript"]) == 6

        decisions = client.get("/api/decisions").json()
        assert any(row["title"].startswith("Diwali trade plan") for row in decisions)

        knowledge_response = client.get("/api/knowledge", params={"entity_id": "MILK-500"})
        assert knowledge_response.status_code == 200
        neighbors = knowledge_response.json()["neighbors"]
        assert any(neighbor["relation"] == "SUPPLIED_BY" for neighbor in neighbors)
