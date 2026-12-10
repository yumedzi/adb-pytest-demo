import subprocess
from dataclasses import dataclass


class AdbError(Exception):
    """adb ran, but reported a problem."""


class AdbTimeout(AdbError):
    """adb did not answer in time."""


@dataclass
class AdbResult:
    stdout: str = ""
    stderr: str = ""
    returncode: int = 0


class SubprocessAdb:
    """Runs the real adb program."""

    def run(self, args, timeout=10):
        try:
            done = subprocess.run(
                ["adb"] + args,
                capture_output=True,
                text=True,
                check=False,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            raise AdbTimeout(f"no answer in {timeout}s")
        return AdbResult(done.stdout, done.stderr, done.returncode)
