"""Readable scoring example with the selection rule corrected."""

RUNS = [
    {"team": "Atlas", "seconds": 42.5, "valid": True},
    {"team": "Atlas", "seconds": 9.8, "valid": True},
    {"team": "Atlas", "seconds": 37.2, "valid": True},
    {"team": "Atlas", "seconds": 51.0, "valid": False},
]


def eligible_runs(runs: list[dict[str, object]], team_name: str) -> list[float]:
    times = []
    for run in runs:
        seconds = run["seconds"]
        if (run["team"] == team_name and run["valid"] is True
                and isinstance(seconds, (int, float)) and seconds >= 10):
            times.append(float(seconds))
    return times


def best_time(times: list[float]) -> float | None:
    """The smallest eligible time is the fastest run."""
    if not times:
        return None
    return min(times)


if __name__ == "__main__":
    eligible = eligible_runs(RUNS, "Atlas")
    print(f"Atlas best valid run: {best_time(eligible)} seconds")
