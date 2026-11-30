import logging

from device_client import print_summary


def test_save_props(client, tmp_path):
    target = tmp_path / 'props.txt'
    client.save_props(target)
    assert '[ro.product.model]: [Pixel 8]' in target.read_text()


def test_summary_is_printed(client, capsys):
    print_summary(client)
    assert capsys.readouterr().out == 'Pixel 8 (Android 14), battery 87%\n'


def test_commands_are_logged(client, caplog):
    caplog.set_level(logging.INFO, logger='adb')
    client.battery_level()
    assert 'dumpsys battery' in caplog.text
