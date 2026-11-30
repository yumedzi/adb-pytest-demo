import pytest

from device_client import parse_battery_level, parse_devices
from fake_adb import BATTERY


@pytest.mark.smoke
def test_parse_devices_one_device():
    text = 'List of devices attached\nemulator-5554\tdevice\n\n'
    assert parse_devices(text) == {'emulator-5554': 'device'}


def test_parse_devices_none():
    assert parse_devices('List of devices attached\n\n') == {}


@pytest.mark.smoke
def test_battery_level_found():
    assert parse_battery_level(BATTERY.format(level=87)) == 87


def test_battery_level_missing():
    with pytest.raises(ValueError, match='no battery level'):
        parse_battery_level('Current Battery Service state:\n')
