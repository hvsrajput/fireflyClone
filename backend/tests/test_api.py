"""
Backend API tests — verifies core endpoints work correctly against seeded data.
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture(scope="module")
def client():
    """Create a test client that shares the app's lifespan (DB is seeded)."""
    with TestClient(app) as c:
        yield c


class TestHealthCheck:
    def test_health(self, client):
        response = client.get("/api/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"


class TestMeetingsAPI:
    def test_list_meetings(self, client):
        """GET /api/meetings should return paginated seeded meetings."""
        response = client.get("/api/meetings")
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
        assert data["total"] >= 8  # We seed 8 meetings
        assert len(data["items"]) > 0

    def test_list_meetings_pagination(self, client):
        """Pagination params should limit results."""
        response = client.get("/api/meetings?page=1&limit=3")
        assert response.status_code == 200
        data = response.json()
        assert len(data["items"]) == 3
        assert data["limit"] == 3
        assert data["page"] == 1

    def test_list_meetings_search(self, client):
        """Search by title should filter results."""
        response = client.get("/api/meetings?q=Sprint")
        assert response.status_code == 200
        data = response.json()
        assert data["total"] >= 1
        for item in data["items"]:
            assert "sprint" in item["title"].lower()

    def test_list_meetings_sort_oldest(self, client):
        """Sort=oldest should return meetings in ascending date order."""
        response = client.get("/api/meetings?sort=oldest")
        assert response.status_code == 200
        data = response.json()
        dates = [item["date"] for item in data["items"]]
        assert dates == sorted(dates)

    def test_get_meeting_detail(self, client):
        """GET /api/meetings/{id} should return full detail."""
        # First get the list to find a valid ID
        list_resp = client.get("/api/meetings?limit=1")
        meeting_id = list_resp.json()["items"][0]["id"]

        response = client.get(f"/api/meetings/{meeting_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == meeting_id
        assert "title" in data
        assert "transcript_lines" in data
        assert "summary" in data
        assert "key_topics" in data
        assert "action_items" in data
        assert "participants" in data
        # Verify nested data exists from seed
        assert len(data["transcript_lines"]) > 0
        assert data["summary"] is not None
        assert len(data["action_items"]) > 0

    def test_get_meeting_not_found(self, client):
        response = client.get("/api/meetings/99999")
        assert response.status_code == 404

    def test_create_meeting(self, client):
        """POST /api/meetings should create a new meeting."""
        payload = {
            "title": "Test Meeting",
            "date": "2025-06-15T10:00:00",
            "duration_seconds": 1800,
            "participants": [
                {"name": "Test User", "email": "test@example.com"}
            ],
        }
        response = client.post("/api/meetings", json=payload)
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Test Meeting"
        assert len(data["participants"]) == 1

    def test_update_meeting(self, client):
        """PATCH /api/meetings/{id} should update meeting metadata."""
        list_resp = client.get("/api/meetings?limit=1")
        meeting_id = list_resp.json()["items"][0]["id"]

        response = client.patch(
            f"/api/meetings/{meeting_id}",
            json={"title": "Updated Title"},
        )
        assert response.status_code == 200
        assert response.json()["title"] == "Updated Title"

    def test_delete_meeting(self, client):
        """DELETE /api/meetings/{id} should remove the meeting."""
        # Create one to delete
        create_resp = client.post("/api/meetings", json={
            "title": "To Delete",
            "date": "2025-06-15T10:00:00",
            "duration_seconds": 600,
            "participants": [],
        })
        meeting_id = create_resp.json()["id"]

        response = client.delete(f"/api/meetings/{meeting_id}")
        assert response.status_code == 204

        # Verify it's gone
        get_resp = client.get(f"/api/meetings/{meeting_id}")
        assert get_resp.status_code == 404


class TestTranscriptAPI:
    def test_get_transcript(self, client):
        """GET /api/meetings/{id}/transcript should return transcript lines."""
        list_resp = client.get("/api/meetings?limit=1")
        meeting_id = list_resp.json()["items"][0]["id"]

        response = client.get(f"/api/meetings/{meeting_id}/transcript")
        assert response.status_code == 200
        data = response.json()
        assert "lines" in data
        assert "query" in data
        assert "match_count" in data

    def test_search_transcript(self, client):
        """Transcript search should return matching line IDs."""
        list_resp = client.get("/api/meetings?limit=1")
        meeting_id = list_resp.json()["items"][0]["id"]

        response = client.get(f"/api/meetings/{meeting_id}/transcript?q=the")
        assert response.status_code == 200
        data = response.json()
        assert data["query"] == "the"
        assert data["match_count"] >= 0


class TestActionItemsAPI:
    def test_create_action_item(self, client):
        """POST /api/meetings/{id}/action-items should create an action item."""
        list_resp = client.get("/api/meetings?limit=1")
        meeting_id = list_resp.json()["items"][0]["id"]

        response = client.post(
            f"/api/meetings/{meeting_id}/action-items",
            json={"text": "New test action item", "assignee": "Test User"},
        )
        assert response.status_code == 201
        data = response.json()
        assert data["text"] == "New test action item"
        assert data["is_complete"] is False

    def test_update_action_item(self, client):
        """PATCH /api/action-items/{id} should update an action item."""
        # Create one first
        list_resp = client.get("/api/meetings?limit=1")
        meeting_id = list_resp.json()["items"][0]["id"]
        create_resp = client.post(
            f"/api/meetings/{meeting_id}/action-items",
            json={"text": "To update"},
        )
        item_id = create_resp.json()["id"]

        response = client.patch(
            f"/api/action-items/{item_id}",
            json={"is_complete": True},
        )
        assert response.status_code == 200
        assert response.json()["is_complete"] is True

    def test_delete_action_item(self, client):
        """DELETE /api/action-items/{id} should remove the item."""
        list_resp = client.get("/api/meetings?limit=1")
        meeting_id = list_resp.json()["items"][0]["id"]
        create_resp = client.post(
            f"/api/meetings/{meeting_id}/action-items",
            json={"text": "To delete"},
        )
        item_id = create_resp.json()["id"]

        response = client.delete(f"/api/action-items/{item_id}")
        assert response.status_code == 204


class TestParticipantsAPI:
    def test_list_participants(self, client):
        """GET /api/meetings/participants should return all participants."""
        response = client.get("/api/meetings/participants")
        assert response.status_code == 200
        data = response.json()
        assert len(data) >= 8  # We seed 10 participants
