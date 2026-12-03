# Notebook 16 run review — 2026-12-03
Run validation_16/20261203T131227832981Z. All seven output files inspected. 25 gradient rows, 3 conditional comparisons, zero errors. Python 3.13.18, NumPy 2.4.6, pandas 2.2.3. Exact historical ESCS merge: school ID sets and student ID sets match; 6814 of 6814 records matched, 0 unmatched/unused, 83 missing trend ESCS. This reruns the historical join with explicit checks, not the entire Notebook11. Source archive hash printed by notebook but not saved in returned aggregate output; no independently authenticated raw archive.

## 2018–2022 common ESCS metric
| Model | 2018 | 2022 |
|---|---:|---:|
| A unadjusted |11.912680|11.527210|
| B grade |2.260318|5.851235|
| C school FE |.697614|2.838397|
| D grade+school FE |.666691|3.216512|
| E D−B |−1.593628|−2.634723|

A 2022−2018 −.385470, SE 2.287654, CI [−4.869271,4.098331], raw p .866190, Holm .999656. D +2.549821, SE 1.268188, CI [.064173,5.035469], raw p .044367, Holm .133102. E −1.041095, SE 1.542911, CI [−4.065202,1.983011], raw p .499828, Holm .999656. Three-test family fixed before Notebook16 run but after earlier exploration. Intervals marginal, not multiplicity-adjusted. No rejection after Holm, not proof of equality. Independent-cycle variance conditional on metric and recalibration, no full linking assessment. No 2025 trend tests.

Relative weighted midrank per 10 percentile points, 2018/2022/2025: A 5.524079/4.782493/7.112868; B .949650/2.359202/4.679476; C .188092/1.062046/2.634096; D .183033/1.292698/2.557539; E −.766617/−1.066504/−2.121936. Ranks recomputed in every replicate. Sample 6731/6836/6360, weighted coverage 98.708/99.564/92.160% within each survey, different from age-population coverage. Relative rank is not absolute wealth or comparable index levels. Descriptive only across cycles.

## New technical validation
OECD (2024), PISA 2022 Technical Report, revised May 2025, DOI https://doi.org/10.1787/01820d6d-en, official PDF https://www.oecd.org/content/dam/oecd/en/publications/reports/2024/03/pisa-2022-technical-report_599753f0/01820d6d-en.pdf. Visually inspected PDF pages 198 (formula 10.9, 80 replicates times .05) and 226 (formulas 11.11–12, 10 PVs; average sampling variance and (1+1/10) times between-PV sample variance). Matches implemented pool() formula for 2022, not proof every estimand validated. General OECD method https://www.oecd.org/en/about/programmes/pisa/how-to-prepare-and-analyse-the-pisa-database.html permits efficient one-PV sampling variance; our all-PV method follows technical report. 2018 mean SE comparison already agrees; 2018 full technical formulas not revisited here. 2022 exact official benchmark SEs still pending. PISA 2025 database https://www.oecd.org/en/data/datasets/pisa-2025-database.html inspected, no rescaled text located; absence of text does not prove no harmonization resource exists. OECD 2022 database explicitly lists historical ESCS rescaled indices. Maintain 2025 descriptive-only rank comparison. OECD GPS and country note report 2022–25 science mean decline not statistically significant; official assessment distinct from our own trend tests. G03 advanced, not passed universally. G07 partially addressed, H3 inconclusive.
