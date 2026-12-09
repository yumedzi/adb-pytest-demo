from unittest.mock import Mock

from adb_runner import AdbResult, AdbTimeout
from device_client import DeviceClient


def test_one_timeout_is_retried(monkeypatch, fake_adb):
    run = Mock(side_effect=[AdbTimeout('slow'), AdbResult(stdout='Pixel 8\n')])
    monkeypatch.setattr(fake_adb, 'run', run)
    client = DeviceClient(fake_adb, fake_adb.serial, retries=1)
    assert client.model == 'Pixel 8'
    assert run.call_count == 2


def test_command_sent_to_adb(monkeypatch, fake_adb, client):
    run = Mock(wraps=fake_adb.run)
    monkeypatch.setattr(fake_adb, 'run', run)
    assert client.model == 'Pixel 8'
    run.assert_called_once_with(
        ['-s', 'emulator-5554', 'shell', 'getprop ro.product.model'], timeout=10)
