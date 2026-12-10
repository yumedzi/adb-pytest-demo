from adb_runner import AdbError, AdbTimeout


def parse_battery_level(text):
    """Pick the level out of the output of `dumpsys battery`."""
    for line in text.splitlines():
        line = line.strip()
        if line.startswith('level:'):
            return int(line.split(':')[1])
    raise ValueError('no battery level in the dumpsys output')


class DeviceClient:
    """What tests talk to. Only this class knows how adb is called."""

    def __init__(self, runner, serial, retries=0):
        self.runner = runner
        self.serial = serial
        self.retries = retries

    def shell(self, command):
        """Run one command on the phone and return what it printed."""
        result = self.run_with_retries(['-s', self.serial, 'shell', command])
        if result.returncode != 0:
            raise AdbError(result.stderr.strip())
        return result.stdout

    def run_with_retries(self, args):
        for _ in range(self.retries):
            try:
                return self.runner.run(args)
            except AdbTimeout:
                pass                      # no answer: try again
        return self.runner.run(args)      # last try: a timeout goes to the caller

    def model(self):
        return self.shell('getprop ro.product.model').strip()

    def android_version(self):
        return int(self.shell('getprop ro.build.version.release'))

    def battery_level(self):
        return parse_battery_level(self.shell('dumpsys battery'))

    def is_installed(self, package):
        return f'package:{package}' in self.shell('pm list packages').splitlines()
