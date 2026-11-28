from scanner.scorer import best_channel, mean_rssi

SCAN = [
    {"channel": 1, "rssi": -40},
    {"channel": 1, "rssi": -55},
    {"channel": 11, "rssi": -60},
    {"channel": 11, "rssi": -70},
]


def test_best_channel_picks_least_loaded():
    assert best_channel(SCAN, [1, 6, 11]) == 6


def test_mean_rssi():
    assert mean_rssi(SCAN) == -56.25


def test_mean_rssi_empty_scan():
    assert mean_rssi([]) is None
