import pytest


@pytest.fixture
def installed_app(fake_adb):
    fake_adb.packages.append('com.example.app')    # setup: adb install
    yield 'com.example.app'
    fake_adb.packages.remove('com.example.app')    # teardown: adb uninstall


def test_app_is_installed(client, installed_app):
    assert client.is_installed(installed_app)
