"""Compares the computed EU shares with the published ones and writes out/checks.txt. It recomputes them with the
functions of 01_eu_share.py. An optional argument names another edition of the file of counts.

Match rule (census project): within 4 percent of the published number; when a plainly wrong calculation would also pass
that band, the result must round to the number as printed. Here the wrong calculation is the plain average of the countries.
"""
import importlib.util, os, sys
from decimal import Decimal, ROUND_HALF_UP

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("eu", os.path.join(HERE, "01_eu_share.py"))
eu = importlib.util.module_from_spec(spec); spec.loader.exec_module(eu)
IN = os.path.join(HERE, "..", "inputs")
shares = eu.read_shares(os.path.join(IN, "isoc_e_aits.tsv.gz"))
COUNTS_FILE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(IN, "refpop_ENT_2009-2025.xlsx")
counts = eu.read_counts(COUNTS_FILE)

one = lambda x: float(Decimal(repr(round(x, 9))).quantize(Decimal("0.1"), ROUND_HALF_UP))
rounds = lambda x, p: one(x) == p
near = lambda x, p: abs(x / p - 1) <= 0.04
word = lambda ok: "passed" if ok else "FAILED"
out = []
say = lambda s="": out.append(s)
run = lambda y, s, w=None: eu.eu_share(shares, counts, y, s, w or eu.default_year(counts, y))

say("A. MAIN OUTPUT: all enterprises with 10 or more, survey of 2026, counts of the default year")
m = run(2026, "GE10")
say(f"computed {m['computed']:.3f} | published {m['published']} | gap {100 * (m['computed'] / m['published'] - 1):+.1f} percent | counts of {m['counts_year']}")
say(f"  within 4 percent: {word(near(m['computed'], m['published']))}")
say(f"  plain average of the 27 countries, no counts: {m['plain_average']:.2f}, within 4 percent: {'yes, so the band cannot decide' if near(m['plain_average'], m['published']) else 'no'}")
say(f"  rounds to the published digit (the rule that decides): {word(rounds(m['computed'], m['published']))}")
say(f"  rounding of the country shares moves the EU share by at most 0.05: from {m['computed'] - .05:.3f} to {m['computed'] + .05:.3f}, so it "
    + ("could" if one(m['computed'] - .05) <= m['published'] <= one(m['computed'] + .05) else "cannot") + " explain the gap")

say("\nB. EARLIER SURVEYS, counts of the same year")
ok = avg_ok = avg_near = n = 0
for y in (2021, 2023, 2024, 2025):
    for s in eu.SIZES:
        r = run(y, s); p = r["published"]; hit = rounds(r["computed"], p)
        n += 1; ok += hit; avg_ok += rounds(r["plain_average"], p); avg_near += near(r["plain_average"], p)
        t = "" if hit else ("; inside the rounding of the country shares" if one(r["computed"] - .05) <= p <= one(r["computed"] + .05) else "; outside the rounding of the country shares")
        say(f"{y} {s:7s} computed {r['computed']:.3f} | published {p} | {word(hit)}{t}")
say(f"round to the published digit: {ok} of {n}. The plain average: {avg_ok} of {n} ({avg_near} of {n} within 4 percent)")

say("\nC. SIZE GROUPS, survey of 2026, counts of the default year")
for s in list(eu.SIZES)[1:]:
    r = run(2026, s)
    say(f"{s:7s} computed {r['computed']:.3f} | published {r['published']} | {word(rounds(r['computed'], r['published']))} | countries left out: {r['left_out']}")

say("\nD. NUMBER OF ENTERPRISES (the article: 1.55 million; about 83, 14 and 3 percent small, medium and large)")
for y in (2024, 2025):
    c = {s: counts[y, "EU27_2020", s] for s in eu.SIZES}
    say(f"counts of {y}: {c['GE10'] / 1000:.3f} million; " + ", ".join(f"{100 * c[s] / c['GE10']:.1f}" for s in list(eu.SIZES)[1:]) + " percent")

say("\nE. BELGIUM BY SUBTRACTION (thousand enterprises with 10 or more; last count printed in the file: "
    + "{1:.1f} in {0})".format(*max((y, v) for (y, c, s), v in counts.items() if c == "BE" and s == "GE10")))
for y in (2021, 2023, 2024, 2025):
    w, blank = eu.weights(counts, y, "GE10")
    parts = sum(eu.weights(counts, y, s)[0]["BE"] for s in list(eu.SIZES)[1:])
    say(f"{y}: {w['BE']:.1f}; sum of the three size groups {parts:.1f}; blank in the file: {','.join(blank)}")

say("\nF. DIAGNOSTIC ONLY: the main output with counts of other years. None of these is the result.")
for y in (2021, 2022, 2023, 2024, 2025):
    r = run(2026, "GE10", y)
    say(f"counts of {y}: {r['computed']:.3f}, German enterprises {counts[y, 'DE', 'GE10']:.1f} thousand")

say("\nG. DIAGNOSTIC ONLY: the coverage of the two files. Repair of motor vehicles is in the counts (NACE Rev. 2, division 45, with")
say("the trade in motor vehicles) and outside the coverage of the 2026 survey (NACE Rev. 2.1, group 95.3).")
w, _ = eu.weights(counts, 2025, "GE10")
g45 = eu.read_counts(COUNTS_FILE, "G45")
car = {c: g45[2025, c, "GE10"] for c in eu.EU if (2025, c, "GE10") in g45}
none = [c for c in eu.EU if c not in car]
rest = (g45[2025, "EU27_2020", "GE10"] - sum(car.values())) / sum(w[c] for c in none)
car.update({c: rest * w[c] for c in none})
less = {c: w[c] - car[c] for c in eu.EU}
say(f"division 45, counts of 2025: {sum(car.values()):.1f} thousand enterprises; no count printed for {','.join(none)}, given the rest of the EU total in proportion to size")
say(f"main output with all of division 45 taken out of the counts of 2025: {sum(less[c] * shares[2026, c, 'GE10'] for c in eu.EU) / sum(less.values()):.3f}")
open(os.path.join(HERE, "..", "out", "checks.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
