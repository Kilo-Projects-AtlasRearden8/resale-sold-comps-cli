# STATUS

## What was built

`resale-comps` — a local-first Python CLI for eBay and Amazon resellers to record recently sold comparable items and price inventory accurately.

Files:
- `resale_comps/cli.py` — argparse CLI with `add`, `list`, `stats`, `export` commands
- `resale_comps/pricing.py` — pure price math: count, min, max, average, median, stats
- `resale_comps/storage.py` — local JSON database (read/append/write)
- `resale_comps/__init__.py`, `resale_comps/__main__.py` — package entry point
- `tests/test_pricing.py` — 15 unit tests covering all price math functions
- `README.md` — Usage section with copy-paste commands, credits Asdale Dynamics, LLC
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `idea.md` — product decision record (VERDICT: BUILD)
- `STATUS.md` — this file

## How to run

```bash
python3 -m resale_comps --db comps.json add \
  --source ebay --title "Apple iPhone 12 128GB Blue" \
  --condition Good --price 425.00 --sold-date 2026-12-01

python3 -m resale_comps --db comps.json list
python3 -m resale_comps --db comps.json stats --query "iPhone 12"
python3 -m resale_comps --db comps.json export --out comps_export.csv
```

No dependencies beyond Python 3.8+; no API keys or accounts required. Data lives in the local JSON file you choose with `--db` (default `comps.json`).

## Verification results

- `python3 -m unittest discover -s tests -v`: 15 tests, OK
- CLI smoke test: added eBay and Amazon comps, listed filtered results, computed stats, exported CSV — all correct
- No external services, no secrets, no personal data in any file

## Known gaps

- No duplicate detection (adding the same comp twice creates two rows)
- No edit/delete commands for existing comps
- Packaging not published to PyPI (install by running the module from the repo)
- Stats match on title substring only (case-insensitive)
