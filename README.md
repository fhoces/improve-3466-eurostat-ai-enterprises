# Improvement of "Use of artificial intelligence in enterprises" (Eurostat)

Statistics Explained article, December 2026 edition.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

**Level since 29 December 2026: 6 of 6.** The census project's match rule changed that day to within 10 percent of the printed number, with no rounding condition; see the note of that date at the end of the report. 29 December 2026: level 4 to 6, match rule changed to within 10 percent of the printed number (was 4 percent and rounding).

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written by the
census project from Eurostat's documentation, that computes the EU share of enterprises using AI from the published country shares and the
number of enterprises in each country. The 2026 result misses: 32.32 percent against 32.5 published. Everything is in `improved/`. It holds
none of Eurostat's files.

## Where to get the original materials

- **The article**: https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Use_of_artificial_intelligence_in_enterprises&oldid=726996.
  Eurostat published no code for it. Section 2 of the report lists the places searched.
- **Country shares** (Eurostat table isoc_e_aits, public):
  https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/isoc_e_aits?format=TSV&compressed=true.
- **Number of enterprises by country** (Eurostat, surveys of 2009 to 2025, public):
  https://circabc.europa.eu/d/d/workspace/SpacesStore/30b07a98-c721-4bd5-ad4b-8c37ccaef8e0/refpop.xlsx.
- **Compilers' manual for the 2025 survey**, with the formula in section 5.1:
  https://ec.europa.eu/eurostat/web/products-manuals-and-guidelines/w/ks-01-25-065.
- **Survey answers of the enterprises**: private, held by the national statistical offices.

## Running

Python 3.11 with openpyxl. From `improved/`, with the two public files in `inputs/` under the names in `inputs/SOURCES.tsv`:

    python3 -I code/01_eu_share.py          # the EU shares
    python3 -I code/02_checks.py            # comparison with the published ones
    python3 -I tests/test_new_counts.py     # made-up numbers, needs no input file
