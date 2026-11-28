"""Legal 2.4 GHz Wi-Fi channels per regulatory domain."""

CHANNELS_24GHZ = {
    "CA": list(range(1, 12)),
    "US": list(range(1, 12)),
    "WORLD": list(range(1, 14)),
}


def legal_channels(country: str) -> list[int]:
    """Channels a device may use in the given country (falls back to WORLD)."""
    return CHANNELS_24GHZ.get(country.upper(), CHANNELS_24GHZ["WORLD"])
