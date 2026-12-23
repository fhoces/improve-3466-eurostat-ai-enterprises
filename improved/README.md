# EU share of enterprises using AI, computed from the country shares

Study: Eurostat, "Use of artificial intelligence in enterprises", Statistics Explained, December 2026 edition. Eurostat
publishes no code for it. This folder holds our Python code for the last step only: from the published country shares to the
EU share. **The 2026 number misses: 32.32 against 32.5 published.** The full account is in [IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).

## Scripts (run from this folder)
1. `python3 -I code/01_eu_share.py` multiplies each country's share by its number of enterprises, adds up, and divides by the
   total number. Four size groups, surveys of 2021, 2023, 2024, 2025 and 2026. Writes `out/eu_share.tsv`.
2. `python3 -I code/02_checks.py` compares with the published EU shares. Writes `out/checks.txt`.
3. `python3 -I tests/test_new_counts.py` tests the reading of a later file of counts, on made-up numbers. It needs no input file.

Python 3.11.11 with openpyxl 3.1.5. A few seconds in all.

## Switches
- `--counts-year 2024` uses the counts of one year for every survey. A diagnostic, not the default.
- `--counts-file <file>` reads another edition of the file of counts. `02_checks.py <file>` takes it as its first argument.
- Default: the counts of the survey's own year, or the nearest earlier year when they are not posted (2025 for 2026).

## When Eurostat posts the counts of the 2026 survey
Save the new file under `inputs/`, then run both scripts with it. The code takes the 2026 counts by itself, and stops
if it does not know the label of their activity total. On 23 December 2026 they were not posted.

## Inputs (public, not in the repository; addresses and checksums in `inputs/SOURCES.tsv`)
- `inputs/isoc_e_aits.tsv.gz`: Eurostat table isoc_e_aits, the shares by country and size. It also holds the published EU
  shares, which the code uses only to compare.
- `inputs/refpop_ENT_2009-2025.xlsx`: Eurostat, "Metadata reference population ENT survey 2009-2025", the number of enterprises
  by country, size and activity.

The survey answers of the enterprises are private. They stay with the national statistical offices.

`out/choices.tsv` lists every choice.
