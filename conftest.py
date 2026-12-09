import pytest

from adb_runner import SubprocessAdb
from device_client import DeviceClient


def pytest_addoption(parser):
    parser.addoption('--device', default=None,
                     help='serial of a connected phone; runs the tests marked device')


def pytest_collection_modifyitems(config, items):
    if config.getoption('--device'):
        return
    skip = pytest.mark.skip(reason='needs --device SERIAL')
    for item in items:
        if 'device' in item.keywords:
            item.add_marker(skip)


@pytest.fixture
def phone(request):
    """A client for the real phone given with --device."""
    return DeviceClient(SubprocessAdb(), request.config.getoption('--device'))
