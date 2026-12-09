import pytest
from rest_framework.test import APIClient

@pytest.mark.django_db
def test_lawyer_directory_filters(sample_lawyers):
    c = APIClient()
    assert c.get("/api/v1/lawyers/?city=New%20Delhi").data["count"] == 1
    assert c.get("/api/v1/lawyers/?city=Chennai").data["count"] == 0
    assert c.get("/api/v1/lawyers/?specialization=corporate-law").data["count"] == 1
