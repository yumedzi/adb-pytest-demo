import pytest

from adb_runner import AdbError, AdbResult, AdbTimeout


def test_timeout_is_raised(fake_adb, client):
    fake_adb.slow = True
    with pytest.raises(AdbTimeout):
        client.battery_level()


def test_garbled_output(monkeypatch, fake_adb, client):
    garbled = AdbResult(stdout='Segmentation fault\n')
    monkeypatch.setattr(fake_adb, 'run', lambda args, timeout=10: garbled)
    with pytest.raises(ValueError):
        client.battery_level()


def test_adb_server_died(monkeypatch, fake_adb, client):
    dead = AdbResult(stderr='error: closed\n', returncode=1)
    monkeypatch.setattr(fake_adb, 'run', lambda args, timeout=10: dead)
    with pytest.raises(AdbError, match='closed'):
        client.model
