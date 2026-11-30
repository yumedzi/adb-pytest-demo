import pytest

from device_client import parse_battery_level, parse_devices
from fake_adb import BATTERY


@pytest.mark.parametrize('level', [0, 5, 50, 100])
def test_battery_level_values(level):
    assert parse_battery_level(BATTERY.format(level=level)) == level


@pytest.mark.parametrize('text, expected', [
    ('List of devices attached\nA1\tdevice\n\n', {'A1': 'device'}),
    ('List of devices attached\nA1\toffline\nB2\tdevice\n\n',
     {'A1': 'offline', 'B2': 'device'}),
    ('List of devices attached\n\n', {}),
], ids=['one', 'offline-and-online', 'none'])
def test_parse_devices_table(text, expected):
    assert parse_devices(text) == expected
