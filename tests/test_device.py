import pytest


@pytest.mark.device
def test_battery_is_a_percentage(phone):
    assert 0 <= phone.battery_level() <= 100


@pytest.mark.device
def test_settings_app_is_installed(phone):
    assert phone.is_installed('com.android.settings')
