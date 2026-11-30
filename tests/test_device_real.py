import pytest


@pytest.mark.device
def test_real_battery_is_a_percentage(client):
    assert 0 <= client.battery_level() <= 100
