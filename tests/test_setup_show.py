import pytest


@pytest.fixture
def low_battery(fake_adb):
    fake_adb.battery = 4
    yield fake_adb
    fake_adb.battery = 87


def test_low_battery(client, low_battery):
    assert client.battery_level() < 10
