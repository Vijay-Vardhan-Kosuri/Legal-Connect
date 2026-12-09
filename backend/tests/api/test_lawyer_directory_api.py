import pytest
from rest_framework.test import APIClient

@pytest.mark.django_db
def test_public_directory_shows_only_approved_lawyers(sample_lawyers):
    res = APIClient().get("/api/v1/lawyers/")
    assert res.status_code == 200
    assert res.data["count"] == 1
