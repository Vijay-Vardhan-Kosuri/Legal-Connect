import pytest

@pytest.mark.django_db
def test_client_profile_str(sample_clients):
    c1 = sample_clients["client1"]
    assert "Client:" in str(c1)
