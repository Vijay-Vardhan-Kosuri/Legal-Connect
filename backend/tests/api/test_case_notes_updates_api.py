import pytest

@pytest.mark.django_db
def test_case_status_update_and_note_api(auth_client, role_users, sample_case):
    c = auth_client(role_users["lawyer1"])
    upd = c.post(f"/api/v1/cases/{sample_case.id}/update-status/", {"status": "PENDING_HEARING", "progress_percentage": 60}, format="json")
    assert upd.status_code == 200
    assert upd.data["progress_percentage"] == 60
    note = c.post(f"/api/v1/cases/{sample_case.id}/notes/", {"title": "Note 1", "content": "Details"}, format="json")
    assert note.status_code == 201
