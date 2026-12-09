# adb-pytest-demo

A small test suite for code that drives an Android device through `adb`, written to be run **without a device**.
It is the code from the chapter [Testing Android Devices with pytest](https://book.onpy.dev/chapter/adv17-adb-testing/),
which walks through these files and the commands below one by one.

## What is inside

| File | Role |
|---|---|
| `adb_runner.py` | `AdbResult`, the error classes and `SubprocessAdb`, the runner that calls the real `adb` |
| `fake_adb.py` | `FakeAdb`, a runner that answers from canned data |
| `device_client.py` | `DeviceClient` and the parsers for adb's text |
| `conftest.py` | the real phone: option `--device`, the `phone` fixture, skipping of device tests |
| `tests/conftest.py` | fake fixtures: `fake_adb`, `client`, and the parametrized `any_phone` |
| `tests/test_*.py` | the tests, from basics to mocking; `test_device.py` needs a phone |

## Run it

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest                       # fake mode, no device needed
pytest -m smoke -v           # only the smoke tests
pytest -m "not device"       # what a CI job without phones runs
pytest --junitxml=report.xml # a report for CI
pytest --setup-show tests/test_fixtures.py
```

## Try a real device

Install `adb`, connect a phone with USB debugging on, and find its serial with `adb devices`:

```bash
pytest -v --device SERIAL tests/test_device.py
```

Tests marked `device` use the `phone` fixture and run only with `--device`; without it they are skipped.
All other tests use the fake and run the same way with or without a phone.

## Requirements

Python 3.11 or newer and `pytest`; mocks come from `unittest.mock` in the standard library. `adb` is needed only for `--device`.
