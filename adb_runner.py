import subprocess
from dataclasses import dataclass


class AdbError(Exception):
    """adb ran, but reported a problem."""


class AdbTimeout(AdbError):
    """adb did not answer in time."""


@dataclass
class AdbResult:
    stdout: str = ''
    stderr: str = ''
    returncode: int = 0


class SubprocessAdb:
    """Runs the real adb program."""

    def run(self, args, timeout=10):
        try:
            done = subprocess.run(['adb', *args], capture_output=True,
                                  text=True, timeout=timeout)
        except subprocess.TimeoutExpired as exc:
            raise AdbTimeout(f'adb {" ".join(args)}: no answer in {timeout}s') from exc
        return AdbResult(done.stdout, done.stderr, done.returncode)
