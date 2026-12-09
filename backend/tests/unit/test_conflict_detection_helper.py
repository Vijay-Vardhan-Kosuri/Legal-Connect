import pytest
from datetime import time
from apps.appointments.serializers import has_appointment_conflict

@pytest.mark.django_db
def test_conflict_detection_overlapping_times(sample_appointment):
    assert has_appointment_conflict(
        sample_appointment.lawyer, sample_appointment.scheduled_date, time(11, 15), time(11, 45)
    ) is True
    assert has_appointment_conflict(
        sample_appointment.lawyer, sample_appointment.scheduled_date, time(12, 0), time(12, 30)
    ) is False
