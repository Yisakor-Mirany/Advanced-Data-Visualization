# Advanced Data Visualization

**AD450 course project.** Three interactive Plotly visualizations built from real, public datasets with Python and
pandas:

1. **Bubble chart**: wealth vs. health vs. population across 142 countries (Gapminder, 2007)
2. **Funnel chart**: customer conversion on a real e-commerce site (Retailrocket, June 2015 visitor cohort)
3. **Candlestick chart**: Apple (AAPL) daily stock prices for calendar year 2016

All the analysis is in [`advanced_visualization.ipynb`](advanced_visualization.ipynb). It is saved with every output,
including the interactive charts, already executed.

## Project overview

Each part of the notebook follows the same workflow: **load → inspect → clean and validate → compute → visualize →
interpret**. Every number in the written analysis is calculated in a code cell right above it, and findings that come
from the data are kept separate from possible explanations.

| Notebook section | Contents |
|---|---|
| Part 1 – Context and Motivation | Why these datasets were chosen and the economic/business reality behind each one |
| Part 2 – Bubble Chart | Gapminder 2007: GDP per capita (log x), life expectancy (y), population (size), continent (color + shape) |
| Part 3 – Funnel Chart | Retailrocket: four sequential stages, conversion %, absolute and % drop-off, recommended business action |
| Part 4 – Candlestick Chart | AAPL 2016: OHLC validation, trend, trading ranges, volatility, rule-based resistance detection |
| Part 5 – Conclusion | Summary of findings and what kind of information each chart type communicates |

## Repository structure

```
.
├── advanced_visualization.ipynb   # main notebook (executed, outputs saved)
├── pyproject.toml                 # project metadata and dependencies (uv)
├── uv.lock                        # exact, locked dependency versions
├── README.md                      # this file
├── .gitignore
├── data/
│   ├── README.md                  # sources, licenses, timeframes, preprocessing decisions
│   ├── gapminder_five_year.csv
│   ├── retailrocket_events_june2015_cohort.csv.gz
│   └── aapl_daily_2015_2017.csv
├── images/                        # static PNG previews of the three charts (for GitHub)
└── scripts/
    └── prepare_data.py            # rebuilds every file in data/ from the original sources
```

## Dataset sources

| Chart | Dataset | Source | License | Timeframe used |
|---|---|---|---|---|
| Bubble | Gapminder (via the `gapminder` data package) | <https://github.com/jennybc/gapminder> · <https://www.gapminder.org/data/> | CC0 (package) / CC BY 4.0 (Gapminder) | 2007 |
| Funnel | Retailrocket e-commerce dataset, `events.csv` | <https://www.kaggle.com/datasets/retailrocket/ecommerce-dataset> | CC BY-NC-SA 4.0 | Visitors first seen in June 2015, 30-day window each |
| Candlestick | Apple (AAPL) daily prices (Yahoo Finance, via Plotly datasets) | <https://raw.githubusercontent.com/plotly/datasets/master/finance-charts-apple.csv> | MIT | 2016-01-01 to 2016-12-31 |

See [`data/README.md`](data/README.md) for full descriptions, exact download URLs, how the Retailrocket mirror was
verified, and every preprocessing step.

## Visualizations

### 1. Bubble chart: Wealth vs. Health (Gapminder 2007)
`plotly.express.scatter` with a log-scaled GDP axis, bubble area proportional to population, and continent shown by
both color and marker shape. Hovering shows country, continent, GDP per capita, life expectancy, and population.

![Bubble chart](images/bubble_chart_gapminder_2007.png)

### 2. Funnel chart: E-commerce conversion (Retailrocket)
`plotly.express.funnel` showing unique visitors at each stage (Visited → Viewed a product → Added to cart → Completed a
purchase), with raw counts, % of all visitors, and % of the previous stage. Hovering also shows the drop-off.

![Funnel chart](images/funnel_chart_retailrocket.png)

### 3. Candlestick chart: Apple stock in 2016
`plotly.graph_objects.Candlestick` with green (up) and red (down) candles, weekends removed from the axis, the year's low
annotated, and the resistance zone found by a documented rule shaded in gray.

![Candlestick chart](images/candlestick_chart_aapl_2016.png)

> The PNGs above are static previews. GitHub does not run the JavaScript Plotly needs, so open the notebook in
> VS Code or Jupyter to use the interactive versions (hover, zoom, pan, legend toggling).

## Installation

Requirements: **Python 3.11+** and **[uv](https://docs.astral.sh/uv/)**.

1. Install uv if you don't have it (see <https://docs.astral.sh/uv/getting-started/installation/>):

   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. Clone the repository and enter it:

   ```bash
   git clone https://github.com/Yisakor-Mirany/Advanced-Data-Visualization.git
   ```

   ```bash
   cd Advanced-Data-Visualization
   ```

3. Create the virtual environment (`.venv/`) and install the exact locked versions of pandas, matplotlib, seaborn,
   plotly, notebook, nbformat, and ipykernel:

   ```bash
   uv sync
   ```

## Running the notebook

**Option A: VS Code**

1. Open the project folder in VS Code (with the *Python* and *Jupyter* extensions installed).
2. Open `advanced_visualization.ipynb`.
3. Click **Select Kernel** (top right) → **Python Environments** → choose `.venv (Python 3.x)` in this folder.
4. Click **Run All**.

**Option B: Jupyter in the browser**

```bash
uv run jupyter notebook advanced_visualization.ipynb
```

**Option C: Run every cell from the command line and save the outputs into the notebook**

```bash
uv run jupyter nbconvert --to notebook --execute --inplace advanced_visualization.ipynb
```

The notebook reads only the local files in `data/`, so it needs no internet connection.
To rebuild the data files from the original online sources (optional):

```bash
uv run python scripts/prepare_data.py
```

## Key findings

**Gapminder 2007**
- Wealth and health are strongly related: the correlation between log10(GDP per capita) and life expectancy is **0.81**.
- Europe (median ≈ \$28,050 GDP per capita, 78.6 years) and Oceania sit in the upper right; Africa (median ≈ \$1,450,
  52.9 years) dominates the lower left, and all five of the lowest life expectancies (under 43 years) are African.
- Exceptions: South Africa, Botswana, Gabon, and Equatorial Guinea have GDP per capita above \$9,000 but life
  expectancy of only 49–57 years.
- Population is very concentrated: China and India alone are **38.9%** of the 6.25 billion people represented, and both
  sit in the middle of the chart. The 20 countries above \$30,000 per person hold only 12.4%.

**Retailrocket funnel (299,189 first-time visitors in June 2015, 30-day window)**

| Stage | Visitors | % of all visitors | % of previous stage |
|---|---:|---:|---:|
| Visited the store | 299,189 | 100.00% | – |
| Viewed a product | 298,613 | 99.81% | 99.81% |
| Added to cart | 7,355 | 2.46% | 2.46% |
| Completed a purchase | 2,229 | 0.75% | 30.31% |

- **Largest drop-off: Viewed a product → Added to cart**, with 291,258 visitors lost (97.5%).
- Cart abandonment: 5,126 of 7,355 carters (69.7%) did not purchase.
- 71.5% of product viewers viewed only one product.
- Recommended action: A/B-test product-page improvements aimed at the view-to-cart step (clear price and shipping info,
  stock status, reviews, recommendations), then cart-abandonment follow-ups. The causes are hypotheses: the hashed data
  cannot confirm them.

**Apple (AAPL) 2016**
- Closed the year at \$115.82, up **9.9%** from \$105.35 on January 4. The lowest close was \$90.34 (May 12) and the
  highest close was \$118.25 (October 25).
- First half: a price floor around \$89.50–\$92.60 (the monthly lows of January, February, April, May, and June).
  From August on, the price never traded below \$102.53.
- Most volatile month: January (daily-return std ≈ 2.8%). The largest single-day moves (−6.6% Jan 27, +6.5% Jul 27,
  −6.3% Apr 27) were mostly overnight gaps.
- Calmest months: August, October, and December (std < 0.85%).
- Resistance supported by the data: **≈ \$118.02–\$118.69** (October 11 and December 28 peaks, no close above it in between).

## Tools

Python 3.11+, uv, pandas, Plotly (Express and Graph Objects), Jupyter Notebook, nbformat, ipykernel. matplotlib and
seaborn are installed as part of the required course environment. The interactive charts in this project are made with
Plotly.

## License and attribution

The code in this repository is for educational use. The datasets keep their original licenses (see the table above).
The Retailrocket subset is shared under **CC BY-NC-SA 4.0** with attribution to Retailrocket and may not be used
commercially.
