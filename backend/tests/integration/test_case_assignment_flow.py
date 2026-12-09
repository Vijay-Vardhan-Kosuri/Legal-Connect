import pytest

@pytest.mark.django_db
def test_lawyer_assigns_paralegal_to_case(auth_client, role_users, sample_case):
    res = auth_client(role_users["lawyer1"]).post(
        f"/api/v1/cases/{sample_case.id}/assign/",
        {"user": role_users["paralegal"].id, "role_in_case": "LEGAL_ASSISTANT"},
        format="json",
    )
    assert res.status_code == 201
