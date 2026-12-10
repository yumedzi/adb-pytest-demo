# adb-pytest-demo

A small test suite for code that drives an Android device through `adb`, written to be run **without a device**.
It is the code from the chapter [Testing Android Devices with pytest](https://book.onpy.dev/chapter/adv17-adb-testing/),
which walks through these files and the commands below one by one.

## What is inside

| File | Role |
|---|---|
| `adb_runner.py` | `AdbResult`, the error classes and `SubprocessAdb`, the runner that calls the real `adb` |
| `fake_adb.py` | `FakeAdb`, a runner that answers from canned data |
| `device_client.py` | `DeviceClient`, the only class that knows how adb is called, and the battery parser |
| `tests/conftest.py` | fixtures for the fake phone: `fake_adb`, `client`, `any_phone` |
| `conftest.py` | the real phone: the `--device` option and the `phone` fixture |
| `tests/test_*.py` | the tests: client, fixtures, phones, mocks, the real phone |
| `basics/` | pytest basics on the battery parser (not in the default run: `pytest basics`) |

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest                        # 17 passed, 2 skipped: no phone needed
pytest -m "not device"        # what a CI job without phones runs
pytest --junitxml=report.xml  # a report for CI
pytest --setup-show tests/test_fixtures.py
pytest basics                 # the basics examples
```

## Try a real device

Install `adb`, connect a phone with USB debugging on, and find its serial with `adb devices`:

```bash
pytest -v --device SERIAL tests/test_device.py
```

Tests that use the `phone` fixture run only with `--device` (and with `adb` installed); without it they are skipped.
All other tests use the fake and run the same way with or without a phone.

## Requirements

Python 3.11 or newer and `pytest`; mocks come from `unittest.mock` in the standard library. `adb` is needed only for `--device`.
