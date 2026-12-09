import pytest
from datetime import date, time
from apps.hearings.models import Hearing

@pytest.mark.django_db
def test_receptionist_cannot_view_hearings(auth_client, role_users, sample_case):
    Hearing.objects.create(
        case=sample_case, title="Hearing", hearing_date=date.today(), hearing_time=time(10, 0), court_name="HC"
    )
    res = auth_client(role_users["receptionist"]).get("/api/v1/hearings/")
    assert res.status_code == 200
    assert res.data["count"] == 0
