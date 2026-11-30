import logging
import re
from pathlib import Path

from adb_runner import AdbError, AdbTimeout

log = logging.getLogger('adb')


def parse_devices(text):
    """Turn the output of `adb devices` into {serial: state}."""
    devices = {}
    for line in text.splitlines()[1:]:
        if line.strip():
            serial, state = line.split('\t')
            devices[serial] = state
    return devices


def parse_battery_level(text):
    """Pick the level out of the output of `dumpsys battery`."""
    match = re.search(r'^\s*level: (\d+)$', text, re.MULTILINE)
    if match is None:
        raise ValueError('no battery level in the dumpsys output')
    return int(match.group(1))


class DeviceClient:
    """What tests talk to. Only this class knows how adb is called."""

    def __init__(self, runner, serial, retries=0):
        self.runner = runner
        self.serial = serial
        self.retries = retries

    def shell(self, command, timeout=10):
        args = ['-s', self.serial, 'shell', command]
        log.info('adb %s', ' '.join(args))
        for attempt in range(self.retries + 1):
            try:
                result = self.runner.run(args, timeout=timeout)
                break
            except AdbTimeout:
                if attempt == self.retries:
                    raise
        if result.returncode != 0:
            raise AdbError(result.stderr.strip())
        return result.stdout

    def get_prop(self, name):
        return self.shell(f'getprop {name}').strip()

    @property
    def model(self):
        return self.get_prop('ro.product.model')

    @property
    def android_version(self):
        return int(self.get_prop('ro.build.version.release'))

    def battery_level(self):
        return parse_battery_level(self.shell('dumpsys battery'))

    def is_installed(self, package):
        lines = self.shell('pm list packages').splitlines()
        return f'package:{package}' in lines

    def save_props(self, path):
        Path(path).write_text(self.shell('getprop'))


def print_summary(client):
    print(f'{client.model} (Android {client.android_version}), '
          f'battery {client.battery_level()}%')
