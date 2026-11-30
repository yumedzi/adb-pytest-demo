from adb_runner import AdbResult, AdbTimeout

BATTERY = """Current Battery Service state:
  AC powered: false
  USB powered: true
  status: 3
  level: {level}
  scale: 100
  temperature: 281
"""


class FakeAdb:
    """Answers like adb does, from canned data. No device needed."""

    def __init__(self, serial='emulator-5554', model='Pixel 8', android='14',
                 battery=87, packages=None, state='device'):
        self.serial = serial
        self.state = state
        self.props = {'ro.product.model': model,
                      'ro.build.version.release': android}
        self.battery = battery
        self.packages = packages or ['com.android.settings', 'com.android.chrome']
        self.calls = []
        self.slow = False

    def run(self, args, timeout=10):
        self.calls.append(list(args))
        if self.slow:
            raise AdbTimeout(f'adb {" ".join(args)}: no answer in {timeout}s')
        if args == ['devices']:
            return AdbResult(f'List of devices attached\n{self.serial}\t{self.state}\n\n')
        if args[:2] != ['-s', self.serial]:
            return AdbResult(stderr=f"error: device '{args[1]}' not found\n", returncode=1)
        if self.state != 'device':
            return AdbResult(stderr=f'error: device {self.state}\n', returncode=1)
        command = ' '.join(args[3:])
        if command == 'getprop':
            lines = [f'[{key}]: [{value}]' for key, value in self.props.items()]
            return AdbResult('\n'.join(lines) + '\n')
        if command.startswith('getprop '):
            return AdbResult(self.props.get(command[8:], '') + '\n')
        if command == 'dumpsys battery':
            return AdbResult(BATTERY.format(level=self.battery))
        if command == 'pm list packages':
            return AdbResult(''.join(f'package:{name}\n' for name in self.packages))
        return AdbResult(stderr=f'/system/bin/sh: {command}: inaccessible or not found\n',
                         returncode=127)
