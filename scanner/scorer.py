"""Pick the least congested channel from scan results."""


def channel_load(scan: list[dict]) -> dict[int, int]:
    """Count access points per channel."""
    load: dict[int, int] = {}
    for ap in scan:
        load[ap["channel"]] = load.get(ap["channel"], 0) + 1
    return load


def best_channel(scan: list[dict], candidates: list[int]) -> int:
    """Least-loaded candidate channel; ties go to the lower channel."""
    load = channel_load(scan)
    return min(candidates, key=lambda ch: (load.get(ch, 0), ch))


def mean_rssi(scan: list[dict]) -> float | None:
    """Average signal strength in dBm, or None for an empty scan."""
    if not scan:
        return None
    return sum(ap["rssi"] for ap in scan) / len(scan)
