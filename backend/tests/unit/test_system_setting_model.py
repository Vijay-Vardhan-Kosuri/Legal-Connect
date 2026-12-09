import pytest
from apps.audit.models import SystemSetting

@pytest.mark.django_db
def test_system_setting_creation():
    s = SystemSetting.objects.create(key="billing.gst_rate", value={"rate": 18}, category="billing")
    assert s.value["rate"] == 18
