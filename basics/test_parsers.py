import pytest

from device_client import parse_battery_level
from fake_adb import BATTERY


@pytest.mark.smoke
def test_battery_level_found():
    assert parse_battery_level(BATTERY.format(level=87)) == 87


def test_battery_level_with_spaces():
    assert parse_battery_level('   level: 5   \n') == 5


def test_battery_level_missing():
    with pytest.raises(ValueError, match='no battery level'):
        parse_battery_level('Current Battery Service state:\n')
