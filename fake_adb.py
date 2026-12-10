from adb_runner import AdbResult, AdbTimeout

BATTERY = """Current Battery Service state:
  AC powered: false
  level: {level}
  scale: 100
"""


class FakeAdb:
    """Answers like adb does, from canned data. No phone needed."""

    def __init__(self, model='Pixel 8', android='14', battery=87):
        self.serial = 'emulator-5554'
        self.model = model
        self.android = android
        self.battery = battery
        self.packages = ['com.android.settings', 'com.android.chrome']
        self.state = 'device'   # or 'offline', 'unauthorized'
        self.slow = False       # True: every command times out

    def run(self, args, timeout=10):
        if self.slow:
            raise AdbTimeout(f'no answer in {timeout}s')
        if self.state != 'device':
            return AdbResult(stderr=f'error: device {self.state}', returncode=1)
        command = args[-1]      # args = ['-s', serial, 'shell', command]
        if command == 'getprop ro.product.model':
            return AdbResult(self.model + '\n')
        if command == 'getprop ro.build.version.release':
            return AdbResult(self.android + '\n')
        if command == 'dumpsys battery':
            return AdbResult(BATTERY.format(level=self.battery))
        if command == 'pm list packages':
            return AdbResult(''.join(f'package:{name}\n' for name in self.packages))
        return AdbResult(stderr=f'{command}: not found', returncode=127)
