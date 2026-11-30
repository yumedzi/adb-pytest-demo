import pytest

from adb_runner import AdbError


def test_model(client):
    assert client.model == 'Pixel 8'


def test_battery_level(client):
    assert client.battery_level() == 87


def test_is_installed(client):
    assert client.is_installed('com.android.chrome')
    assert not client.is_installed('com.example.missing')


def test_offline_device(fake_adb, client):
    fake_adb.state = 'offline'
    with pytest.raises(AdbError, match='offline'):
        client.model


def test_unknown_command(client):
    with pytest.raises(AdbError, match='not found'):
        client.shell('frobnicate')
