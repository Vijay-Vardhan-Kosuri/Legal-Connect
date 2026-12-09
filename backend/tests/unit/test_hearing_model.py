import pytest
from datetime import date, time
from apps.hearings.models import Hearing, HearingStatus

@pytest.mark.django_db
def test_hearing_creation(sample_case, role_users):
    h = Hearing.objects.create(
        case=sample_case, title="Motion Hearing", hearing_date=date.today(), hearing_time=time(10, 30), court_name="Delhi High Court"
    )
    assert h.status == HearingStatus.SCHEDULED
