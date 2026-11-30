from adb_runner import AdbResult, AdbTimeout
from device_client import DeviceClient


def test_one_timeout_is_retried(mocker, fake_adb):
    answer = AdbResult(stdout='Pixel 8\n')
    run = mocker.patch.object(fake_adb, 'run',
                              side_effect=[AdbTimeout('slow'), answer])
    client = DeviceClient(fake_adb, fake_adb.serial, retries=1)
    assert client.model == 'Pixel 8'
    assert run.call_count == 2


def test_command_sent_to_adb(mocker, fake_adb, client):
    spy = mocker.spy(fake_adb, 'run')
    client.model
    spy.assert_called_once_with(
        ['-s', 'emulator-5554', 'shell', 'getprop ro.product.model'], timeout=10)
