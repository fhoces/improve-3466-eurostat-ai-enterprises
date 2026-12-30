# Improvement report: Use of artificial intelligence in enterprises (Eurostat)

**The 2026 number misses.** The code gives 32.32 percent of EU enterprises using AI. Eurostat published 32.5.

- Of 16 earlier EU shares (surveys of 2021, 2023, 2024 and 2025, four size groups each), 14 round to the published digit.
- A plain average of the 27 countries, with no weights, gives 33.21. That is also within 4 percent of 32.5. So being within
  4 percent proves nothing here, and the result had to round to 32.5.
- The survey answers of the enterprises are private. This work starts from the country shares that Eurostat publishes.

| | |
|---|---|
| Study | Use of artificial intelligence in enterprises |
| Authors | Eurostat, 2026 |
| Version used | Statistics Explained article, December 2026 edition, https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Use_of_artificial_intelligence_in_enterprises&oldid=726996 |
| Census score before | 3 of 6: data private (the survey answers stay with the national statistical offices); code not published |
| Census score after | 6 of 6 since 29 December 2026 (matches, from raw data), under the match rule of that date: within 10 percent of the printed number (note of 29 December 2026 below). Before: 4 of 6: the code runs, and its result does not match the published number; mark "our code; country shares as published; counts of the 2025 survey" |
| Date | 23 December 2026 |
| Done by | Claude Opus 5.6 (searches, plan, code and checks), under the census project's improvement protocol |
| Cost | 2.61 dollars at API list prices: 1.21 for the searches, the code and its checks and 1.40 for the second check and this repository |

## 1. Summary
Eurostat publishes the share of enterprises using AI in each country, but no code for the EU share. This work adds Python code
that computes the EU share from the country shares and the number of enterprises in each country. The new score means that the
code runs on public files and that its 2026 result does not round to the published one.

## 2. What the authors published
The article, a workbook with the values of its figures, eight database tables, the survey's metadata page and a manual for the
national offices. Eurostat also publishes the number of enterprises behind the shares, in a file reached from the metadata page.
No code. Places searched:

- Eurostat's GitHub account, 23 December 2026: 95 repositories, none on this survey by name or description.
- GitHub code search for the table's name, 23 December 2026: two projects of other people, not opened and not used.
- DataCite, 23 December 2026: nothing.
- Zenodo and OSF, 22 December 2026: nothing by Eurostat.
- Harvard Dataverse, 22 December 2026: refused the script. Its deposits are covered by DataCite.
- The folder of the survey's annexes, 23 December 2026: seven items. The file of counts stops at the 2025 survey. It is dated
  11 December 2025.

## 3. What was improved
- `code/01_eu_share.py` computes the EU share. It multiplies each country's share by its number of enterprises, adds up, and
  divides by the total. This is the formula of Eurostat's compilers' manual for the 2025 survey, section 5.1, printed page 253:
  the EU ratio is the sum of the numerators over all Member States, divided by the sum of the denominators.
  Manual: https://ec.europa.eu/eurostat/web/products-manuals-and-guidelines/w/ks-01-25-065
- `code/02_checks.py` compares the results with the published EU shares.
- `tests/test_new_counts.py` tests, on made-up numbers, that counts of the 2026 survey are used when they come.

## 4. How it was checked
The checks were run by the agent that wrote the code and run again by a second agent, which also computed the main number with its own
script and opened the manual. A match means that the result rounds to the published digit.

- **Main number: failed.** 32.32 against 32.5, which is 0.5 percent low.
  - The country shares are published with one decimal. That rounding moves the EU share by at most 0.05 points, up to 32.37.
    It cannot explain the gap.
  - The likely cause is the counts. Those of the 2026 survey are not posted, so the code uses those of the 2025 survey. This
    cannot be confirmed until the 2026 counts are out.
  - The two files do not cover exactly the same enterprises (section 6). The part that could be tested moves the result to 32.31,
    so it does not explain the gap.
- **Earlier EU shares: 14 of 16 passed.** The two misses are 7.67 against 7.6 (2021, all enterprises) and 19.96 against 19.9
  (2025, all enterprises). The rounding of the country shares can explain both.
- **A wrong version fails, as it should.** The plain average of the countries rounds to the published digit in 2 of the same 16
  cases. It is within 4 percent in 12 of them.
- **Size groups in 2026: 1 of 3 passed.** Large 70.82 against 70.8. Small 28.64 against 28.8 and medium 46.79 against 46.4 failed.
- **Number of enterprises: fell short.** The article says 1.55 million. The 2025 counts give 1.528 million, and the 2024 counts
  1.547 million. The split by size agrees: 83.3, 13.8 and 2.9 percent against about 83, 14 and 3.
- **Belgium's count, taken by subtraction: passed.** It is 28,700 enterprises in 2025. The three size groups add up to it. The
  last count printed for Belgium was 28,900, in 2016.
- **Second run: passed.** The outputs came back identical.
- **Error found by the second agent, corrected.** The first code knew only the old label of the activity total. Counts of 2026
  under a new label would have been passed over with no message. The code now reads the new labels and stops at an unknown one.
  No result changed.

**Counts of other years, a diagnostic and not a result.** For the 2026 number: 32.68 (2021), 32.69 (2022), 32.60
(2023), 32.54 (2024) and 32.32 (2025). The 2024 counts would round to 32.5. They were not used, because choosing them for that reason would be fitting the answer. Between 2024
and 2025 the count of German enterprises fell from 360,900 to 324,000, the largest change of any country.

## 5. What it does not do
- It does not check AI use. The country shares are taken as published, and nothing here tests how they were measured.
- It does not rebuild the country shares. The survey answers are private.
- It covers one number and its size groups. The article's other figures and tables (sectors, types of AI, purposes) are not computed.
- It says nothing about the United States. Neither does the article.

## 6. Choices the paper does not state
All are in `out/choices.tsv`. The ones that matter:

- Year of the counts: the survey's own year, and 2025 for the 2026 survey, because it is the nearest in time.
- Belgium: its counts are left blank as unreliable. They are taken as the published EU total minus the other 26 countries.
- Portugal: its 2026 share for medium-sized enterprises is not published. It is left out of that size group only. By the
  manual (section 5.2), values flagged as unreliable are not published by country and do enter the EU total. The main number is
  not affected.
- Activities: the shares carry the labels of the new European classification (NACE Rev. 2.1) and the counts those of the old one
  (Rev. 2). Each is the total of the activities the survey covers, without the financial sector. They are close and not identical.
  Repair of motor vehicles was in division 45 of Rev. 2, which the survey covered to 2025. In Rev. 2.1 it is group 95.3, and the
  metadata page lists only group 95.1 of that division for 2026. The counts have no separate line for it. With all of division 45
  taken out, trade in motor vehicles included, the result is 32.31. Other moves between the two classifications were not tested.

## 7. How to get the data
Both inputs are public Eurostat files. The repository holds no data. Checksums are in `inputs/SOURCES.tsv`.

- Shares: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/isoc_e_aits?format=TSV&compressed=true (saved 22 December
  2026). Eurostat may revise the table.
- Counts: https://circabc.europa.eu/d/d/workspace/SpacesStore/30b07a98-c721-4bd5-ad4b-8c37ccaef8e0/refpop.xlsx (saved 23 December
  2026). Eurostat warns in the file that the counts show relative size and do not suit absolute figures. Here they serve as weights.
- Survey answers: private, held by the national statistical offices. Not requested.

## 8. How to run it
Python 3.11.11 with openpyxl 3.1.5. Put the two files in `inputs/` under the names in `inputs/SOURCES.tsv`. From the folder `improved/`:

```
python3 -I code/01_eu_share.py
python3 -I code/02_checks.py
python3 -I tests/test_new_counts.py
```

The last command needs no input file.

When Eurostat posts the counts of the 2026 survey, save the file and give it to both scripts:

```
python3 -I code/01_eu_share.py --counts-file inputs/<new file>
python3 -I code/02_checks.py inputs/<new file>
```

If the result then rounds to the published 32.5, the score becomes 6 of 6 (the project lead's ruling of 23 December 2026).

## 9. Files
- `IMPROVEMENT-REPORT.md`: this report. `README.md`: where to get the original materials.
- `improved/`, the files of this work: `README.md`; `code/`, the two scripts; `tests/`, the test; `out/`, the results (`eu_share.tsv`), the checks
  (`checks.txt`) and the choices (`choices.tsv`); `inputs/SOURCES.tsv`, the data list.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. This report was written under the earlier rule (within 4 percent, and in some cases rounding to the printed digits). Nothing in the code or the outputs changed. 32.32 against 32.5 is 0.6 percent below: a match, with the counts of enterprises of 2025 because those of 2026 are not posted. A known wrong method, a plain average of the countries (33.2), also falls within 10 percent. The project lead chose that a known wrong version inside the threshold does not make a match a miss; it is said beside the result, as here. Published shares of a statistical agency count as raw data in the census, so the level is 6 of 6.

29 December 2026: level 4 to 6, match rule changed to within 10 percent of the printed number (was 4 percent and rounding).
