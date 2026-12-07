"""Download the raw public datasets and save the local copies used by the notebook.

This script only needs to be run once (the outputs are already committed in data/).
It is kept in the repository so every preprocessing step is documented and reproducible.

Usage:
    uv run python scripts/prepare_data.py
"""

from pathlib import Path
import io
import urllib.request

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# --- Source URLs ---------------------------------------------------------------
# Gapminder five-year extract from Jenny Bryan's `gapminder` package (CC0 license).
GAPMINDER_URL = (
    "https://raw.githubusercontent.com/jennybc/gapminder/main/"
    "data-raw/08_gap-every-five-years.tsv"
)
# Apple (AAPL) daily prices, Feb 2015 - Feb 2017, originally from Yahoo Finance,
# published in Plotly's public datasets repository (MIT license).
AAPL_URL = "https://raw.githubusercontent.com/plotly/datasets/master/finance-charts-apple.csv"
# Retailrocket "ecommerce-dataset" events.csv (Kaggle, CC BY-NC-SA 4.0).
# Kaggle requires a login, so we fetch a byte-identical public mirror of the original file
# (git blob c890e631bbfe270a18b23792b38aed96652cb0fc, 94,237,913 bytes, 2,756,101 events).
RETAILROCKET_URL = (
    "https://raw.githubusercontent.com/AryKau33/demand-forecasting-retailrocket/main/events.csv"
)
RETAILROCKET_EXPECTED_ROWS = 2_756_101

# Funnel cohort: visitors whose FIRST recorded event happened in June 2015.
COHORT_START = pd.Timestamp("2015-06-01")
COHORT_END = pd.Timestamp("2015-07-01")  # exclusive


def download_bytes(url: str) -> bytes:
    print(f"Downloading {url}")
    with urllib.request.urlopen(url, timeout=300) as response:
        return response.read()


def prepare_gapminder() -> None:
    raw = download_bytes(GAPMINDER_URL)
    gapminder = pd.read_csv(io.BytesIO(raw), sep="\t")
    output_path = DATA_DIR / "gapminder_five_year.csv"
    gapminder.to_csv(output_path, index=False)
    print(f"  saved {len(gapminder):,} rows -> {output_path.name}")


def prepare_aapl() -> None:
    raw = download_bytes(AAPL_URL)
    output_path = DATA_DIR / "aapl_daily_2015_2017.csv"
    output_path.write_bytes(raw)  # saved unchanged; filtering happens in the notebook
    print(f"  saved {len(raw):,} bytes -> {output_path.name}")


def prepare_retailrocket() -> None:
    raw = download_bytes(RETAILROCKET_URL)
    events = pd.read_csv(io.BytesIO(raw))
    if len(events) != RETAILROCKET_EXPECTED_ROWS:
        raise ValueError(f"Unexpected row count {len(events):,}; the mirror may have changed.")

    # Find each visitor's first recorded event across the WHOLE dataset.
    events["event_time"] = pd.to_datetime(events["timestamp"], unit="ms")
    first_seen = events.groupby("visitorid")["event_time"].min()
    cohort_ids = first_seen[(first_seen >= COHORT_START) & (first_seen < COHORT_END)].index

    # Keep every raw event (all dates) for the cohort, in the original column layout.
    cohort_events = events[events["visitorid"].isin(cohort_ids)]
    cohort_events = cohort_events.drop(columns="event_time")
    output_path = DATA_DIR / "retailrocket_events_june2015_cohort.csv.gz"
    cohort_events.to_csv(output_path, index=False, compression="gzip")
    print(
        f"  saved {len(cohort_events):,} events for {len(cohort_ids):,} visitors -> {output_path.name}"
    )


if __name__ == "__main__":
    DATA_DIR.mkdir(exist_ok=True)
    prepare_gapminder()
    prepare_aapl()
    prepare_retailrocket()
