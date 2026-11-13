import pytest
from httpx import AsyncClient, ASGITransport
from backend.app.main import app

@pytest.mark.asyncio
async def test_health_check():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "HEALTHY"
    assert "AUSS Mission Control" in data["service"]

@pytest.mark.asyncio
async def test_live_telemetry():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/telemetry/live")
    assert response.status_code == 200
    data = response.json()
    assert "navigation" in data
    assert "power" in data
    assert data["vehicle"]["id"] == "AUSS-01"

@pytest.mark.asyncio
async def test_missions_list():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/missions")
    assert response.status_code == 200
    missions = response.json()
    assert len(missions) >= 2
    assert any(m["mission_id"] == "AUSS-SIM-001" for m in missions)

@pytest.mark.asyncio
async def test_threats_list_and_review():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/threats")
        assert response.status_code == 200
        threats = response.json()
        assert len(threats) >= 1

        # Test review endpoint on DET-NO-005
        review_resp = await ac.post("/api/v1/threats/DET-NO-005/review", json={
            "review_status": "CONFIRMED_HOSTILE",
            "operator_name": "Test Operator",
            "notes": "Verified diver contact approaching harbour perimeter"
        })
        assert review_resp.status_code == 200
        assert review_resp.json()["review_status"] == "CONFIRMED_HOSTILE"

@pytest.mark.asyncio
async def test_alerts_list_and_ack():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/alerts")
        assert response.status_code == 200
        alerts = response.json()
        assert len(alerts) >= 1
        alert_id = alerts[0]["id"]

        ack_resp = await ac.post(f"/api/v1/alerts/{alert_id}/acknowledge", json={
            "operator_name": "Test Officer",
            "notes": "Acknowledged in test"
        })
        assert ack_resp.status_code == 200
        assert ack_resp.json()["acknowledged"] is True

@pytest.mark.asyncio
async def test_simulation_controls():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        # Pause
        resp = await ac.post("/api/v1/simulation/control", json={"action": "pause"})
        assert resp.status_code == 200
        assert resp.json()["state"]["playback"]["is_running"] is False

        # Resume
        resp = await ac.post("/api/v1/simulation/control", json={"action": "resume"})
        assert resp.status_code == 200
        assert resp.json()["state"]["playback"]["is_running"] is True

@pytest.mark.asyncio
async def test_documents_list():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/documents")
        assert response.status_code == 200
        docs = response.json()
        assert len(docs) >= 5
