from unittest.mock import Mock

from adb_runner import AdbResult, AdbTimeout
from device_client import DeviceClient


def test_command_sent_to_adb():
    runner = Mock()
    runner.run.return_value = AdbResult(stdout='Pixel 8\n')
    client = DeviceClient(runner, 'emulator-5554')
    assert client.model() == 'Pixel 8'
    runner.run.assert_called_once_with(
        ['-s', 'emulator-5554', 'shell', 'getprop ro.product.model'])


def test_one_timeout_is_retried():
    runner = Mock()
    runner.run.side_effect = [AdbTimeout('slow'), AdbResult(stdout='Pixel 8\n')]
    client = DeviceClient(runner, 'emulator-5554', retries=1)
    assert client.model() == 'Pixel 8'
    assert runner.run.call_count == 2
