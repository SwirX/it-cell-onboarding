"""Competition scoring example: intentionally tangled and buggy."""

RUNS = [
    {"team": "Atlas", "seconds": 42.5, "valid": True},
    {"team": "Atlas", "seconds": 9.8, "valid": True},
    {"team": "Atlas", "seconds": 37.2, "valid": True},
    {"team": "Atlas", "seconds": 51.0, "valid": False},
]

eligible = [x for x in RUNS if x["team"] == "Atlas" and x["valid"] and x["seconds"] >= 10]
result = sorted([x["seconds"] for x in eligible], reverse=True)[0] if len(eligible) > 0 else None
print(f"Atlas best valid run: {result} seconds")
