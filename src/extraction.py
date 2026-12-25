import tif1
import pandas as pd
""" STAGING_DIR = Path("data/cache") """

# list to go through using the user inputs
sessions = (["FP1", "FP2", "FP3", "SQ", "SS", "S", "Q", "R"])


# loop through get the session data such as lap and weather
# maybe later in the silver layer add this for the results: [["DriverNumber", "Abbreviation", "FullName", "Position"]]


def get_data(year: int, circuit: str) -> None:
    for i in sessions:
        try:
            session = tif1.get_session(int(year), circuit, i)
            session.load()
        except Exception as exc:
            print(f"Skipping {year} {circuit} {i}: {exc}")
            continue

        laps = session.laps
        weather = session.weather
        results = session.results
        print(i)
        print(laps)
        print(weather)
        print(results)
