def test_android_is_recent(any_phone):
    assert any_phone.android_version >= 12


def test_battery_is_a_percentage(any_phone):
    assert 0 <= any_phone.battery_level() <= 100
