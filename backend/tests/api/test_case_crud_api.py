import pytest
from apps.cases.models import CaseCategory

@pytest.mark.django_db
def test_lawyer_creates_and_retrieves_case(auth_client, role_users, sample_clients, sample_lawyers):
    cat, _ = CaseCategory.objects.get_or_create(slug="civil-law", defaults={"name": "Civil Law"})
    c = auth_client(role_users["lawyer1"])
    res = c.post("/api/v1/cases/", {"title": "Civil Suit", "category": cat.id, "description": "Property boundary", "client": sample_clients["client1"].id}, format="json")
    assert res.status_code == 201
    assert c.get(f"/api/v1/cases/{res.data['id']}/").status_code == 200
