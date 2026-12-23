"""Warn if FORECAST-Sites reports steel routes that the LCA converter does not know (link B12).

The LCA converter (0_convert_FORECAST_steel_to_IAMC.py) stops at any route missing from its file
configuration_file/forecast_steel_routes.yaml, e.g. the hydrogen route DRI-H2-EAF. Run this check on
steel_production.xlsx before the converter, to see which routes are affected and how much steel they make.
The known routes are read from the LCA repository, so the check follows any route the LCA team adds.

Usage:
    python tools/check_steel_routes.py <steel_production.xlsx> [--routes <forecast_steel_routes.yaml>]

It only warns: the workbook is not changed and the exit code is 0 also when there are unknown routes.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml
from openpyxl import load_workbook

ROUTES = (Path(__file__).resolve().parent.parent
          / "model-repos/lca_transience/configuration_file/forecast_steel_routes.yaml")


def unknown_routes(workbook: Path, routes_file: Path) -> dict[str, dict[int, float]]:
    """Return {variable: {year: Mt summed over regions and scenarios}} of the routes the LCA does not know."""
    known = {r["input_variable"] for r in yaml.safe_load(routes_file.read_text(encoding="utf-8"))["routes"]}
    book = load_workbook(workbook, read_only=True, data_only=True)
    rows = book.worksheets[0].iter_rows(values_only=True)
    header = [str(c).strip().lower() for c in next(rows)]
    if "variable" not in header:
        raise ValueError(f"{workbook}: no column 'variable' (found {header})")
    column = header.index("variable")
    years = {i: int(name) for i, name in enumerate(header) if name.isdigit() and len(name) == 4}
    unknown: dict[str, dict[int, float]] = {}
    for row in rows:
        variable = row[column]
        if variable is None or str(variable).strip() in known:
            continue
        totals = unknown.setdefault(str(variable).strip(), dict.fromkeys(years.values(), 0.0))
        for i, year in years.items():
            totals[year] += row[i] or 0.0
    book.close()
    return unknown


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("--routes", type=Path, default=ROUTES)
    args = parser.parse_args(argv)
    unknown = unknown_routes(args.workbook, args.routes)
    if not unknown:
        print("OK: the LCA knows all steel routes in this file")
    for variable, totals in unknown.items():
        amounts = ", ".join(f"{year}: {value:.2f}" for year, value in totals.items() if value) or "zero in all years"
        print(f"WARNING: no LCA mapping for '{variable}' (Mt/year, sum of all rows: {amounts}). "
              "The LCA converter will stop at this route.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
