import pytest

from device_client import parse_battery_level
from fake_adb import BATTERY


@pytest.mark.parametrize('level', [0, 5, 50, 100], ids=['empty', 'low', 'half', 'full'])
def test_battery_level_values(level):
    assert parse_battery_level(BATTERY.format(level=level)) == level
