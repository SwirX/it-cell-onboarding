"""Readable scoring example that deliberately preserves the original bug."""

RUNS = [
    {"team": "Atlas", "seconds": 42.5, "valid": True},
    {"team": "Atlas", "seconds": 9.8, "valid": True},
    {"team": "Atlas", "seconds": 37.2, "valid": True},
    {"team": "Atlas", "seconds": 51.0, "valid": False},
]


def eligible_runs(runs: list[dict[str, object]], team_name: str) -> list[float]:
    """Return valid, non-practice run times for one team."""
    times = []
    for run in runs:
        is_target_team = run["team"] == team_name
        is_valid = run["valid"] is True
        seconds = run["seconds"]
        is_not_practice = isinstance(seconds, (int, float)) and seconds >= 10
        if is_target_team and is_valid and is_not_practice:
            times.append(float(seconds))
    return times


def best_time_preserving_bug(times: list[float]) -> float | None:
    """Select a time, intentionally retaining the original wrong rule."""
    if not times:
        return None
    return max(times)


if __name__ == "__main__":
    eligible = eligible_runs(RUNS, "Atlas")
    print(f"Atlas best valid run: {best_time_preserving_bug(eligible)} seconds")
