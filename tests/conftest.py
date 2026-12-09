import pytest

from device_client import DeviceClient
from fake_adb import FakeAdb


@pytest.fixture
def fake_adb():
    return FakeAdb()


@pytest.fixture
def client(fake_adb):
    return DeviceClient(fake_adb, fake_adb.serial)


PHONES = [
    {'serial': 'emulator-5554', 'model': 'Pixel 8', 'android': '14'},
    {'serial': 'R58M1234', 'model': 'Galaxy S23', 'android': '13'},
    {'serial': '8f3a21c', 'model': 'Redmi Note 12', 'android': '12'},
]


@pytest.fixture(params=PHONES, ids=['pixel', 'galaxy', 'redmi'])
def any_phone(request):
    fake = FakeAdb(**request.param)
    return DeviceClient(fake, fake.serial)
