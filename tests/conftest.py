import pytest

from adb_runner import SubprocessAdb
from device_client import DeviceClient
from fake_adb import FakeAdb

PHONES = [
    {'serial': 'emulator-5554', 'model': 'Pixel 8', 'android': '14'},
    {'serial': 'R58M1234', 'model': 'Galaxy S23', 'android': '13'},
    {'serial': '8f3a21c', 'model': 'Redmi Note 12', 'android': '12'},
]


def real_mode(request):
    return request.config.getoption('--adb-mode') == 'real'


@pytest.fixture
def fake_adb(request):
    if real_mode(request):
        pytest.skip('simulation test: needs the fake adb')
    return FakeAdb()


@pytest.fixture
def client(request):
    if real_mode(request):
        return DeviceClient(SubprocessAdb(), request.config.getoption('--device'))
    fake = request.getfixturevalue('fake_adb')
    return DeviceClient(fake, fake.serial)


@pytest.fixture(params=PHONES, ids=lambda phone: phone['model'].replace(' ', '-'))
def any_phone(request):
    fake = FakeAdb(**request.param)
    return DeviceClient(fake, fake.serial)
