import pytest


def pytest_addoption(parser):
    parser.addoption('--adb-mode', choices=['fake', 'real'], default='fake',
                     help='fake: canned answers (default), real: a connected device')
    parser.addoption('--device', default=None,
                     help='serial of the device for --adb-mode=real')


def pytest_configure(config):
    if config.getoption('--adb-mode') == 'real' and not config.getoption('--device'):
        raise pytest.UsageError('--adb-mode=real needs --device SERIAL')


def pytest_collection_modifyitems(config, items):
    if config.getoption('--adb-mode') == 'real':
        return
    skip_real = pytest.mark.skip(reason='needs --adb-mode=real')
    for item in items:
        if 'device' in item.keywords:
            item.add_marker(skip_real)
