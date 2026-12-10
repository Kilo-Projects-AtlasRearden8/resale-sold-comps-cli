# resale-comps

Local-first CLI for eBay and Amazon resellers to record recently sold comparable items and price inventory accurately. Data stays in a local JSON file — no API keys, no accounts, nothing leaves your machine.

Built and maintained by **Asdale Dynamics, LLC** (Indiana), practical tools for resellers, authors, and small businesses.

## Usage

Run from the repository root:

```bash
python -m resale_comps --db comps.json add \
  --source ebay \
  --title "Apple iPhone 12 128GB Blue" \
  --condition "Good" \
  --price 425.00 \
  --sold-date 2026-12-01 \
  --category "Electronics"

python -m resale_comps --db comps.json add \
  --source amazon \
  --title "Sony WH-1000XM4 Headphones" \
  --condition "Like New" \
  --price 198.50 \
  --sold-date 2026-12-03 \
  --category "Electronics"

python -m resale_comps --db comps.json list --source ebay

python -m resale_comps --db comps.json stats --query "iPhone 12"

python -m resale_comps --db comps.json export --out comps_export.csv
```

Commands:

* `add` — record a sold comparable (`--source ebay|amazon`, `--title`, `--condition`, `--price`, `--sold-date YYYY-MM-DD`, optional `--category`, `--url`, `--notes`)
* `list` — list recorded comps, optional `--source` and `--query` filters
* `stats` — price statistics (count, min, max, average, median) for all comps or a `--query` filter
* `export` — write all comps to a CSV file (`--out`, default `comps_export.csv`)

Store the database wherever you like with `--db`; the default is `comps.json` in the current folder.

## Install

No dependencies are required beyond Python 3.8+. Clone or copy this folder and run with `python -m resale_comps`.

## Tests

Price math is fully unit-tested and runs offline:

```bash
python -m unittest discover -s tests -v
```

or, if pytest is installed:

```bash
pytest
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

Credit: Asdale Dynamics, LLC — beginner-friendly AI education, books, and practical tools for resellers and small businesses. https://dylanasdale.github.io
