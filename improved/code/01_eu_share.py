"""EU share of enterprises using at least one AI technology, computed from the country shares.

  EU share = sum over the 27 countries of (share x number of enterprises) / sum of the number of enterprises

Written from Eurostat's documentation (compilers' manual for the 2025 survey, section 5.1; survey metadata page, sections 4
and 18.5). It is not Eurostat's code: none is published. The country shares are taken as Eurostat publishes them.

  python3 code/01_eu_share.py                       same-year counts; the nearest earlier year where a survey has none
  python3 code/01_eu_share.py --counts-year 2024    one year of counts for every survey (a diagnostic, not the default)
  python3 code/01_eu_share.py --counts-file X.xlsx  another edition of the file of counts

Writes out/eu_share.tsv, or out/eu_share_counts<year>.tsv with --counts-year.
"""
import argparse, csv, gzip, os, re
import openpyxl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
EU = "AT BE BG CY CZ DE DK EE EL ES FI FR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split()
# The total of all activities covered by the survey, financial sector left out. The shares carry the label of NACE Rev. 2.1.
# The counts to 2025 carry the label of NACE Rev. 2. For counts of later surveys the labels of Rev. 2.1 are tried first.
# The two totals are close and not identical: repair of motor vehicles is in the old one and outside the new one.
SHARE_ACTIVITY, COUNT_ACTIVITY = "C10-T951_X_L", "C10TS951XK"
NEW_LABELS = ("C10TT951XL", "C10-T951_X_L")
SIZES = {"GE10": "EGE10", "10-49": "E10T49", "50-249": "E50T249", "GE250": "EGE250"}


def read_shares(path):
    """{(survey year, country, size): percent}. A cell with no number (":") is left out; flags are dropped."""
    out = {}
    with gzip.open(path, "rt") as f:
        years = [int(y) for y in f.readline().rstrip("\n").split("\t")[1:]]
        for line in f:
            key, *cells = line.rstrip("\n").split("\t")
            _, size, activity, tech, unit, geo = key.split(",")
            if (activity, tech, unit) == (SHARE_ACTIVITY, "ANY", "PC_ENT") and size in SIZES:
                for y, cell in zip(years, cells):
                    m = re.match(r"\d+(\.\d+)?", cell)
                    if m:
                        out[y, geo, size] = float(m[0])
    return out


def read_counts(path, activity_wanted=None):
    """{(survey year, country, size): thousand enterprises}. A cell marked unreliable and left blank (".") is left out.
    Stops when the file has a year after 2020 with no total under a known label, so that no year is passed over in silence."""
    sheet = openpyxl.load_workbook(path, read_only=True).worksheets[0]
    back = {v: k for k, v in SIZES.items()}
    found, years = {}, set()
    for year, geo, var, size, activity, unit, value, flag in sheet.iter_rows(min_row=3, max_col=8, values_only=True):
        if (var, unit) == ("ENT", "KENT"):
            years.add(int(year))
            if size in back and isinstance(value, (int, float)):
                found.setdefault((int(year), activity), {})[int(year), geo, back[size]] = float(value)
    out = {}
    for y in years:
        labels = (activity_wanted,) if activity_wanted else (COUNT_ACTIVITY,) if y <= 2025 else NEW_LABELS + (COUNT_ACTIVITY,)
        label = next((x for x in labels if (y, x) in found), None)
        if label:
            out.update(found[y, label])
        elif y > 2020 and not activity_wanted:
            raise SystemExit(f"{y}: the file of counts has no total under the labels {labels}; add its label to NEW_LABELS")
    return out


def weights(counts, year, size):
    """The 27 counts of one year. A single blank country is the published EU total minus the other 26."""
    w = {c: counts[year, c, size] for c in EU if (year, c, size) in counts}
    blank = [c for c in EU if c not in w]
    if len(blank) > 1:
        raise SystemExit(f"{year} {size}: no count for {blank}; only one country can be taken by subtraction")
    if blank:
        w[blank[0]] = counts[year, "EU27_2020", size] - sum(w.values())
        if w[blank[0]] <= 0:
            raise SystemExit(f"{year} {size}: the count of {blank[0]} by subtraction is not positive")
    return w, blank


def eu_share(shares, counts, survey, size, counts_year):
    w, blank = weights(counts, counts_year, size)
    used = [c for c in EU if (survey, c, size) in shares]
    total = sum(w[c] for c in used)
    return {
        "survey": survey, "counts_year": counts_year, "size": size,
        "computed": sum(w[c] * shares[survey, c, size] for c in used) / total,
        "published": shares[survey, "EU27_2020", size],
        "plain_average": sum(shares[survey, c, size] for c in used) / len(used),
        "countries": len(used),
        "left_out": ",".join(c for c in EU if c not in used) or "none",
        "count_by_subtraction": ",".join(blank) or "none",
        "enterprises_thousand": sum(w.values()),
    }


def default_year(counts, survey):
    """The survey's own year, else the nearest earlier year. The rule never looks at the result."""
    return max(y for y, c, s in counts if y <= survey)


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--counts-year", type=int)
    a.add_argument("--counts-file", default=os.path.join(ROOT, "inputs", "refpop_ENT_2009-2025.xlsx"))
    a.add_argument("--shares-file", default=os.path.join(ROOT, "inputs", "isoc_e_aits.tsv.gz"))
    a = a.parse_args()
    shares, counts = read_shares(a.shares_file), read_counts(a.counts_file)
    rows = [eu_share(shares, counts, y, s, a.counts_year or default_year(counts, y))
            for y in sorted({k[0] for k in shares}) for s in SIZES]
    os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
    name = f"eu_share_counts{a.counts_year}.tsv" if a.counts_year else "eu_share.tsv"
    with open(os.path.join(ROOT, "out", name), "w", newline="") as f:
        w = csv.DictWriter(f, rows[0], delimiter="\t", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: f"{v:.3f}" if k in ("computed", "plain_average", "enterprises_thousand") else v for k, v in r.items()})
    for r in rows:
        print(r["survey"], r["size"], f"computed {r['computed']:.2f}", f"published {r['published']}", f"counts of {r['counts_year']}", sep="\t")
