from fake_adb import FakeAdb


def test_battery_raw():
    adb = FakeAdb()
    result = adb.run(['-s', 'emulator-5554', 'shell', 'dumpsys battery'])
    lines = [line for line in result.stdout.splitlines() if 'level' in line]
    level = int(lines[0].split(':')[1])
    assert level > 20
