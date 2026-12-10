import sys

import pytest


@pytest.mark.skip(reason='the screenshot feature is not written yet')
def test_screenshot():
    assert False


@pytest.mark.skipif(sys.platform == 'win32', reason='needs a POSIX shell')
def test_shell_quoting():
    assert True


@pytest.mark.xfail(reason='known bug: tablets report no battery level')
def test_tablet_battery():
    assert False
