import pytest

from device_client import DeviceClient
from fake_adb import FakeAdb


@pytest.fixture
def fake_adb():
    return FakeAdb()


@pytest.fixture
def client(fake_adb):
    return DeviceClient(fake_adb, fake_adb.serial)


PHONES = [('Pixel 8', '14'), ('Galaxy S23', '13'), ('Redmi Note 12', '12')]


@pytest.fixture(params=PHONES, ids=['pixel', 'galaxy', 'redmi'])
def any_phone(request):
    model, android = request.param
    fake = FakeAdb(model=model, android=android)
    return DeviceClient(fake, fake.serial)
