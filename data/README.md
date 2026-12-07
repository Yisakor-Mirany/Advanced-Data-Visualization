# Data Sources and Preprocessing

All three files in this folder are real, publicly available data. They are stored locally so that
`advanced_visualization.ipynb` runs offline without downloading anything. Every file can be rebuilt
from the original sources with:

```bash
uv run python scripts/prepare_data.py
```

| File | Size | Used for |
|---|---|---|
| `gapminder_five_year.csv` | 82 KB, 1,704 rows | Part 2 – Bubble chart |
| `retailrocket_events_june2015_cohort.csv.gz` | 7.4 MB (gzip), 619,940 rows | Part 3 – Funnel chart |
| `aapl_daily_2015_2017.csv` | 60 KB, 506 rows | Part 4 – Candlestick chart |

---

## 1. Gapminder (`gapminder_five_year.csv`)

- **Original source URL:** <https://raw.githubusercontent.com/jennybc/gapminder/main/data-raw/08_gap-every-five-years.tsv>
  (the `gapminder` data package by Jenny Bryan, <https://github.com/jennybc/gapminder>, DOI
  [10.5281/zenodo.594018](https://doi.org/10.5281/zenodo.594018)). The underlying statistics come from the
  Gapminder Foundation, <https://www.gapminder.org/data/>.
- **License:** CC0 (public domain dedication) for the package. Gapminder's own data is released under CC BY 4.0,
  so the Gapminder Foundation is credited here.
- **Description:** 142 countries × 12 years (1952, 1957, …, 2007). Columns: `country`, `continent`, `year`,
  `lifeExp` (life expectancy at birth, years), `pop` (population), `gdpPercap` (GDP per capita, inflation-adjusted US$).
- **Selected timeframe:** the year **2007** only (the most recent year; every country has a complete row).
- **Preprocessing:**
  - The script converts the tab-separated file to CSV. No values are changed.
  - In the notebook, the data is checked for missing values, duplicate country-year rows, positive population and GDP
    (required for a log scale), and realistic life expectancy (20–100 years). All checks pass, and nothing is removed.
  - Text columns are stripped of extra whitespace.

## 2. Retailrocket e-commerce events (`retailrocket_events_june2015_cohort.csv.gz`)

- **Original source URL:** <https://www.kaggle.com/datasets/retailrocket/ecommerce-dataset> (file `events.csv`).
- **License:** CC BY-NC-SA 4.0 (Attribution-NonCommercial-ShareAlike). This subset is redistributed here for
  non-commercial, educational use with attribution to Retailrocket, and under the same license.
- **How it was downloaded:** Kaggle requires a login, so `scripts/prepare_data.py` downloads a public mirror of the
  unchanged original file:
  <https://raw.githubusercontent.com/AryKau33/demand-forecasting-retailrocket/main/events.csv>.
  I verified the mirror against the original: it has the published row count (2,756,101 events) and size
  (94,237,913 bytes), and its git blob hash (`c890e631bbfe270a18b23792b38aed96652cb0fc`) is identical to a second,
  independent public copy (`fabiolariveranoriega/Merchant-Analytics-Platform`, `data/events.csv`).
- **Description:** Raw behavior logs from a real e-commerce website, from 2015-05-03 to 2015-09-18. Each row is one
  event: `timestamp` (Unix milliseconds, UTC), `visitorid`, `event` (`view`, `addtocart`, `transaction`), `itemid`,
  `transactionid` (purchases only). Retailrocket hashed all IDs for confidentiality.
- **Selected timeframe / cohort:** visitors whose **first recorded event in the full dataset falls in June 2015**
  (2015-06-01 to 2015-06-30, UTC): 299,189 visitors. *All* events of those visitors are kept (any date), in the original
  column layout.
- **Why a subset:** The full file is 94 MB, which is too large to keep in a course repository. A single entry-month
  cohort is also the analytically correct unit for a funnel, because every visitor starts at the same time.
- **Preprocessing in the notebook:**
  - Timestamps are converted to datetimes. 86 exact duplicate rows (logging artifacts) are dropped.
  - Validation: only the three expected event types are present, `transactionid` exists exactly on purchase rows, and
    every visitor's first event is in June 2015.
  - Each visitor is observed for exactly **30 days after their first event**, so late-June arrivals are not
    disadvantaged. The data runs to September 18, so no window is cut short.
  - Stages must happen in order: an add-to-cart only counts if it happened at or after the visitor's first product view,
    and a purchase only counts if it happened at or after that first add-to-cart.
- **Known limitation:** The dataset starts on 2015-05-03, so "first recorded event" means first event *in this log*.
  Someone who visited before May 3 but not again until June would still be in the cohort.

## 3. Apple stock prices (`aapl_daily_2015_2017.csv`)

- **Original source URL:** <https://raw.githubusercontent.com/plotly/datasets/master/finance-charts-apple.csv>
  (Plotly's public datasets repository, <https://github.com/plotly/datasets>). The prices were originally downloaded from
  Yahoo Finance (ticker AAPL).
- **License:** MIT (Plotly datasets repository). Historical market prices are factual data.
- **Description:** 506 trading days from 2015-02-17 to 2017-02-16. Columns used: `Date`, `AAPL.Open`, `AAPL.High`,
  `AAPL.Low`, `AAPL.Close`, `AAPL.Volume`. The file also has `AAPL.Adjusted` and three Bollinger-band helper columns
  (`dn`, `mavg`, `up`) plus a `direction` label, which this project does not use.
- **Selected timeframe:** **2016-01-01 to 2016-12-31** (one complete calendar year, 252 trading days, first trading
  day 2016-01-04, last 2016-12-30).
- **Preprocessing:**
  - The file is saved unchanged. In the notebook, columns are renamed (`AAPL.Open` → `Open`, etc.), `Date` is
    converted with `pd.to_datetime`, rows are sorted chronologically, and the data is filtered to 2016.
  - Validation: no missing or non-positive prices, unique dates, and valid OHLC logic
    (`High ≥ max(Open, Close)` and `Low ≤ min(Open, Close)` on every day). All checks pass.
  - Prices are **not split-adjusted** (they are the prices quoted at the time, before Apple's 4-for-1 split in 2020).
