import shutil

import pytest

from adb_runner import SubprocessAdb
from device_client import DeviceClient


def pytest_addoption(parser):
    parser.addoption('--device', help='serial of a connected phone')


@pytest.fixture
def phone(request):
    """A client for the real phone given with --device. Without it: skip."""
    serial = request.config.getoption('--device')
    if serial is None:
        pytest.skip('needs --device SERIAL')
    if shutil.which('adb') is None:
        pytest.skip('adb is not installed')
    return DeviceClient(SubprocessAdb(), serial)
