"""Build the tidy CSVs in data/ from DEFRA's archived workbook (archive/*.ods).

Run: python3 scripts/build.py
"""
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ods import read_ods

ROOT = os.path.join(os.path.dirname(__file__), "..")
WB = os.path.join(ROOT, "archive", "Wild_bird_populations_in_the_UK_and_England.ods")
NOTE = re.compile(r"\s*\[note \d+\]")


def clean(s):
    return NOTE.sub("", s).strip()


def num(s, places):
    s = s.strip()
    if s in ("", "[x]"):
        return ""
    return f"{float(s):.{places}f}"


def table(sheet, header):
    rows = sheet[sheet.index(header) + 1:]
    return [r + [""] * (len(header) - len(r)) for r in rows if any(c.strip() for c in r)]


def write(name, fields, rows):
    with open(os.path.join(ROOT, "data", name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(fields)
        w.writerows(rows)
    print(name, len(rows))


wb = read_ods(WB)
os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)

# Worksheets 1 (UK) and 2 (England): indices by group and year.
H1 = ["Country", "Group", "Subgroup", "Year", "Unsmoothed index", "Smoothed index", "Smoothed 2.5% CI", "Smoothed 97.5% CI"]
idx = []
for s in ("1", "2"):
    for r in table(wb[s], H1):
        idx.append([r[0], clean(r[1]), clean(r[2]), int(r[3]), num(r[4], 3), num(r[5], 3), num(r[6], 3), num(r[7], 3)])
idx.sort(key=lambda r: (r[0] != "UK", r[1], r[2] != "All", r[2], r[3]))
keys = {(r[0], r[1], r[2], r[3]) for r in idx}
assert len(keys) == len(idx), "duplicate index rows"
write("bird-population-indices.csv",
      ["country", "group", "subgroup", "year", "index", "index_smoothed", "index_smoothed_lower", "index_smoothed_upper"], idx)

def annual(r):
    """Average yearly change in percent. For breeding species DEFRA gives the compound
    rate. For wintering waterbirds its column is total change / 100 / years (a linear
    fraction), so recompute the compound rate from total change and the period."""
    if clean(r[1]) != "Wintering waterbirds" or r[8].strip() in ("", "[x]"):
        return num(r[9], 2)
    years = int(r[7]) - int(r[6])
    return f"{((1 + float(r[8]) / 100) ** (1 / years) - 1) * 100:.2f}"


# Worksheets 3 (UK) and 4 (England): species trends.
H3 = ["Country", "Group", "Subgroup", "Common name", "Scientific name", "Period", "Start year", "End year", "Percentage change", "Annual percentage change", "Trend", "Trend sig"]
trend_sig = {"+": "significant increase", "-": "significant decrease", "NS": "not significant", "[x]": ""}
sp = []
for s in ("3", "4"):
    for r in table(wb[s], H3):
        period = {"Long term": "long-term", "Short term": "short-term"}[clean(r[5])]
        sp.append([r[0], clean(r[1]), clean(r[2]), clean(r[3]), clean(r[4]), period,
                   int(r[6]) if r[6].strip() not in ("", "[x]") else "", int(r[7]) if r[7].strip() not in ("", "[x]") else "",
                   num(r[8], 2), annual(r),
                   "" if r[10].strip() == "[x]" else clean(r[10]), trend_sig[r[11].strip()]])
keys = {(r[0], r[1], r[2], r[3], r[5]) for r in sp}
assert len(keys) == len(sp), "duplicate species rows"
write("species-trends.csv",
      ["country", "group", "subgroup", "common_name", "scientific_name", "period", "start_year", "end_year", "percent_change", "annual_percent_change", "trend", "trend_significance"], sp)

# Worksheets 5 (UK) and 6 (England): long and short-term change by group.
H5 = ["Group", "Country", "Subgroup", "Period", "Start year", "Change", "Lower credible interval", "Upper credible interval", "Percentage change", "Significance"]
sig = {"sig": "significant", "ns": "not significant", "[x]": ""}
tr = []
for s in ("5", "6"):
    for r in table(wb[s], H5):
        period = {"Long term": "long-term", "Short term": "short-term"}[clean(r[3])]
        tr.append([r[1], clean(r[0]), clean(r[2]), period, r[4].strip(), num(r[5], 4), num(r[6], 4), num(r[7], 4), num(r[8], 2), sig[r[9].strip()]])
write("group-trends.csv",
      ["country", "group", "subgroup", "period", "start_year", "change_ratio", "change_ratio_lower", "change_ratio_upper", "percent_change", "significance"], tr)
