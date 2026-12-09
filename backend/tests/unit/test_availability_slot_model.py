import pytest
from datetime import time
from apps.appointments.models import AvailabilitySlot

@pytest.mark.django_db
def test_availability_slot_exists(sample_lawyers):
    slots = AvailabilitySlot.objects.filter(lawyer=sample_lawyers["lawyer1"])
    assert slots.count() == 1
    assert slots.first().start_time == time(10, 0)
