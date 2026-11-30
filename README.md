# adb-pytest-demo

A small test suite for code that drives an Android device through `adb`, written to be run **without a device**.
It is the code from the chapter [Testing Android Devices with pytest](https://book.onpy.dev/chapter/adv17-adb-testing/),
where every cell runs in the browser; here the same files run in a terminal.

## What is inside

| File | Role |
|---|---|
| `adb_runner.py` | `AdbResult`, the error classes and `SubprocessAdb`, the runner that calls the real `adb` |
| `fake_adb.py` | `FakeAdb`, a runner that answers from canned data |
| `device_client.py` | `DeviceClient` and the parsers for adb's text |
| `conftest.py` | command-line options `--adb-mode` and `--device`, skipping of device tests |
| `tests/conftest.py` | fixtures: `fake_adb`, `client`, and the parametrized `any_phone` |
| `tests/test_*.py` | the tests, from basics to mocking |

## Run it

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest                       # fake mode, no device needed
pytest -m smoke -v           # only the smoke tests
pytest -m "not device"       # what a CI job without phones runs
pytest --junitxml=report.xml # a report for CI
pytest --setup-show tests/test_setup_show.py
```

## Try a real device

Install `adb`, connect a phone with USB debugging on, and find its serial with `adb devices`:

```bash
pytest --adb-mode=real --device SERIAL -v tests/test_client.py tests/test_device_real.py
```

Tests that need the fake (`fake_adb`) are skipped in real mode; tests marked `device` run only in real mode.
`tests/test_client.py` expects a Pixel 8 with Android 14 and 87 % battery, so on your own phone adjust those values.

## Requirements

Python 3.11 or newer, `pytest` and `pytest-mock`. `adb` is needed only for `--adb-mode=real`.
