# Notebook 23 execution review — 12 December 2026 (final H2 analysis under stopping rule)
Run outputs/audit/validation_23/20261212T232531036331Z (Drive 1CFP0__zVS2Fvd9mFA5Xuyhxolcb9HsKW). Seven outputs reviewed. 189 model rows, zero errors, NB15 D science gate passed (tol .0006), 9/9 planned tests executed, Holm applied. Models CSV retained in nb23_20261212/. No independent microdata rerun.

## Part A audit (before outcomes)
- 2018 labels verified from the OECD 2018 codebook placed on Drive: 897 "Darija" (4,504), 898 "Amazigh" (962), 900 "Another language (MAR)"; counts match the NB15/NB20 crosswalk. The parser's 899 hit is a false match on another country's row (unused by the rule). Register M06 can be closed for 897/898.
- Repetition (`REPEAT`) valid for ≥99.4% weighted in all cycles. Repeated at least once: code 1 74.6% / 75.1% / 68.0%; code 2 45.4% / 46.8% / 45.1%. Mean age identical across codes (15.84 vs 15.86; 15.86 vs 15.86; 15.75 vs 15.78), so lower grade placement reflects repetition, not later age.
- Within the Arabic sample, code 1 = LANGN Arabic (500) only (866 / 733 / 690); code 2 mostly Darija (≈66–68% weighted) and Amazigh (≈12–17%). Darija–Amazigh mixed schools 123 / 102 / 75.

## Arithmetic checks
se² = sampling + imputation variance, CIs, normal p-values, nine-test Holm, Gelbach identity (7e-13): zero discrepancies. Repetition-subsample selection shift ≤0.18 points in all cells.

## Planned tests (science, Holm family of 9)
| Test | 2018 | 2022 | 2025 |
|---|---|---|---|
| B1 grade-10 code2−code1 | 23.06 [10.66, 35.46], Holm .0013 | 23.58 [12.97, 34.20], .0001 | 27.20 [11.38, 43.03], .0030 |
| B2 repetition contribution (no grade) | 8.69 [6.69, 10.68], <.001 | 7.53 [5.32, 9.75], <.001 | 5.78 [3.54, 8.02], <.001 |
| B3 Amazigh−Darija | −1.12 [−7.51, 5.26], 1.00 | −9.40 [−16.44, −2.36], .027 | −1.29 [−10.80, 8.23], 1.00 |
7/9 reject.

## Descriptive results (science)
- Grade strata: grades 10–11 23.73 / 23.86 / 27.02; grades 7–9 9.97 / 6.61 / 20.64. The contrast does not disappear among students in the modal grade; in 2018 and 2022 it is larger there than below it (heterogeneity not formally tested).
- Decomposition with grade and repetition: grade 21.33 / 18.31 / 17.17, repetition 5.37 / 3.69 / 3.40, school 8.27 / 3.79 / 4.32, ESCS ≤0.18. Grade and repetition are two measures of the same progression delay; their joint share (≈26.7 / 22.0 / 20.6) matches NB22's grade share. Without grade, school FE absorbs most of it (19.44 / 13.10 / 13.66), consistent with lower- vs upper-secondary school separation.
- Detailed categories vs Arabic: Darija +14.36 / +11.90 / +23.10; Amazigh +13.23 / +2.49 / +21.81; other +0.49 / +3.11 / +13.62. Both Darija and Amazigh reporters score above Arabic reporters; Amazigh and Darija reporters differ little except in 2022.
- Mathematics and reading show the same pattern (grade-10 contrasts 18–33; repetition 2.8–8.7; Darija and Amazigh above Arabic in every cycle; Amazigh−Darija −1.9 to −8.0).

## Interpretation (bounded)
1. Students who report Arabic as their home language are far more likely to have repeated a grade (≈23–30 pp). Grade progression accounts for most of the raw contrast; household SES accounts for almost none.
2. Progression does not account for the conditional contrast among on-track students: within the same school, grade-10 students reporting Arabic score ≈23–27 science points below those reporting another language.
3. The outlying group is the Arabic reporters, not a particular other language. Amazigh reporters (largest linguistic distance from the Arabic test language) do not consistently score below Darija reporters within schools. This is evidence against a simple home–test linguistic-distance penalty as an account of the H2 contrast, conditional on the model.
4. The pattern is consistent with the "Arabic" response selecting a distinct group of students, possibly through how students interpret the category when Darija is also offered (a response-semantics account), and possibly through unmeasured household or territorial differences. NB23 cannot distinguish these; national question wording remains unverified (request drafted, not sent).
5. Implication for measurement: in Morocco, PISA's "language of the test spoken at home" indicator is unlikely to measure home–test language correspondence as intended, and should not be read as linguistic exposure. Accounting decompositions are not mediation; repetition may follow earlier achievement; restricted population (97.5 / 78.3 / 47.7% weighted); no cross-cycle tests.

## Status
Stopping rule reached: H2 analysis closed. No further H2 specifications except error corrections. Next: write Paper B from NB12–23; Paper A revision in parallel.
