from pathlib import Path

import tif1


STAGING_DIR = Path(__file__).resolve().parents[1] / "data" / "cache"

# list to go through using the user inputs
sessions = (["FP1", "FP2", "FP3", "SQ", "SS", "S", "Q", "R"])


# loop through get the session data such as lap and weather


def get_data(year: int, circuit: str) -> None:

    # checking to make sure input is not faulty or included bad characters
    circuit_key = "_".join(circuit.lower().split())
    if not circuit_key or any(char in circuit_key for char in '/\\:*?"<>|'):
        raise ValueError("Provide a valid circuit name or round number.")
    weekend_dir = STAGING_DIR / f"year={year}" / f"circuit={circuit_key}"

    # do a quick check at first to make sure that the cache don't already exist before writing a new one
    required_files = ["laps.csv", "weather.csv", "results.csv"]

    for i in sessions:
        session_dir = weekend_dir / i
        if all((session_dir / file).is_file() for file in required_files):
            print(f"Skipping {year} {circuit} {i}: Already cached")
            continue
        try:
            session = tif1.get_session(int(year), circuit, i)
            session.load()
        except Exception as exc:
            print(f"Skipping {year} {circuit} {i}: {exc}")
            continue

        session_dir.mkdir(parents=True, exist_ok=True)

        # print out laps, weather and results to csv
        laps = session.laps
        weather = session.weather
        results = session.results

        laps.to_csv(session_dir / "laps.csv", index=False)
        weather.to_csv(session_dir / "weather.csv", index=False)
        results.to_csv(session_dir / "results.csv", index=False)

        print(f"Successfully saved {year} {circuit} {i}")
