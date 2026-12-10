def test_model_is_known(any_phone):
    assert any_phone.model() in ['Pixel 8', 'Galaxy S23', 'Redmi Note 12']


def test_android_is_recent(any_phone):
    assert any_phone.android_version() >= 12
