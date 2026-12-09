import pytest

@pytest.mark.django_db
def test_appointment_number_auto_generated(sample_appointment):
    assert sample_appointment.appointment_number.startswith("APT-")
    assert sample_appointment.fee_amount == sample_appointment.lawyer.consultation_fee
