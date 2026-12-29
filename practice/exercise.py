"""Practice exercise: compute active time from paused robot readings."""

READINGS = [5, 8, 12, 15, 17]
PAUSE_START = 8
PAUSE_END = 13


def active_duration(readings: list[int], pause_start: int, pause_end: int) -> int:
    """Return elapsed active time after the 5-second start boundary."""
    active = [second for second in readings if second >= 5 and not pause_start <= second < pause_end]
    return max(active) - min(active) if active else 0


if __name__ == "__main__":
    print(f"Active run duration: {active_duration(READINGS, PAUSE_START, PAUSE_END)} seconds")
