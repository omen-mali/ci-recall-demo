from scanner.regdomain import legal_channels


def test_canada_stops_at_channel_11():
    assert max(legal_channels("CA")) == 11
    assert 14 not in legal_channels("ca")


def test_unknown_country_uses_world_table():
    assert legal_channels("ZZ") == list(range(1, 14))
