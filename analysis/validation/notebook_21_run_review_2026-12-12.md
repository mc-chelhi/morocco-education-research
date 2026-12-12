# Notebook 21 execution review — 12 December 2026
Runs outputs/audit/validation_21/20261203T170324836274Z (Drive 1oKlUzmpPbbDQ6ujIeESG6dEB58388BPm) and 20261203T170721624148Z (Drive 1ABTTjqCsXcQeCqnZPmN6noLFQDNW_kLG). Six outputs per run reviewed. household_models.csv byte-identical across runs (SHA-256 23120cdf…8a78a3); support/composition/summary sizes identical. Python 3.13.18, numpy 2.4.6, pandas 2.2.3. 99 rows, diagnostics empty, 9/9 planned tests complete. Three aggregate CSVs retained in nb21_20261203/. No independent microdata rerun (processed parquet files not accessible in this session).

## Execution and arithmetic checks
- Frozen code (ab72744) matches NB21 plan: NB15 sample gate (866/5782, 733/4703, 690/2885), processed-file hashes, sentinel fail-fast, fixed full-weight standardisation, school FE by weighted demeaning per replicate, paired PV×replicate differences, NB15 pooling (1/20 Fay coefficient, (1+1/M)B).
- D_full science reproduces NB15/T06 exactly: 13.4615, 10.1400, 22.7143.
- Recomputed from saved aggregates: se² = sampling + imputation variance (max |Δ| 1e-15); 95% CIs; normal p-values; Holm over the nine planned science tests; paired estimates equal differences of model estimates (max |Δ| 8e-15). Zero discrepancies.
- Not independently verifiable here: replicate/PV fits themselves, 2025 variance conventions (G03), national language mappings (G06).

## Results (science, code 2 minus code 1, points)
Conditional on grade, gender and school FE, household SES specification barely moves the contrast:
- D_complete 13.26 / 10.76 / 19.87; no-SES model N 13.15 / 10.64 / 19.50; components C 12.51 / 10.26 / 19.27; components+squares 12.51 / 10.32 / 18.80.
- Adding ESCS to N: +0.11 / +0.12 / +0.36 (all CIs include zero; slight increase, not reduction).
- Replacing ESCS by PARED(INT), HISEI, HOMEPOS: −0.75 / −0.50 / −0.60. Only 2018 rejects (raw p .0016, Holm .0147). Total component adjustment relative to N (C−N, point arithmetic, no saved SE): −0.64 / −0.38 / −0.24, i.e. ≈5% / 4% / 1% of the conditional contrast.
- ESCS curvature (Q−D) −0.22 / −0.07 / −0.48 and component curvature (CQ−C) −0.01 / +0.07 / −0.47: no Holm rejection.
- Mathematics and reading show the same pattern (all paired changes |Δ| < 1 point except 2025 selection rows); descriptive only, no multiplicity family.
- 1/9 planned tests rejects; statistically detectable because paired changes are precise, substantively negligible (0.75 points ≈ 0.01 SD of PISA scale).

## Composition and support
Complete-case means (final weight, no SEs): code 2 higher HISEI (35.2 vs 28.1; 30.6 vs 27.5; 32.3 vs 29.0) and HOMEPOS (by 0.25 / 0.19 / 0.17), slightly lower parental-education years (by 0.08 / 0.29 / 0.26). Mixed SES profile; no elite label warranted.
Component complete-case weighted coverage of full survey 92.6% / 73.5% / 32.7%. 2025 retention differential (code 1 61.1%, code 2 70.1%) and selection shift D_complete−D_full −2.85 [−7.42, 1.73] exceed every SES adjustment. 2025 component results are therefore weak evidence about less than a third of the weighted survey.

## Interpretation and limitations
1. Scope: every NB21 model already conditions on school FE and grade. NB21 answers whether richer household SES measurement explains the *residual within-school* contrast (no, as measured), not whether SES explains the *raw* contrast (47.66 / 35.31 / 46.52). The large NB15 attenuation A→B entered ESCS and grade jointly; the SES share of that attenuation remains unestimated.
2. Within-school ESCS slopes are small (T05 D: 0.77 / 3.22 / 7.15), so little within-school leverage was expected; the null result is partly structural.
3. Student-reported HISEI/PARED/HOMEPOS contain measurement error; adjustment for error-prone controls under-adjusts. Null finding bounds measured, not true, household resources.
4. Grade may be downstream of achievement (repetition); conditioning on it is not neutral. Deferred, as planned.
5. Code contrast remains a reported-category contrast (ST022Q01TA); code 1 within the Arabic sample corresponds to home code 500, code 2 mostly national codes 897/898 (2018/22) and 671/705 (2025), 2022/2025 released labels verified in measurement register M01/M03 (897 Darija, 898 Amazigh; 671 Moroccan Arabic, 705 Standard Moroccan Tamazight); 2018 labels and national wording unverified [corrected 2026-12-12]. Response-semantics explanation (generic Arabic vs Moroccan Arabic labelling) is neither supported nor excluded by NB21.
6. Post-exploration sensitivity; candidate normal inference; no causal mediation; no cross-cycle comparison.

Bounded manuscript statement: "Within schools and grades, replacing ESCS by its parental-education, occupational-status and home-possession components, or allowing curvature, changes the reported other-language contrast by less than one point in every cycle and domain; measured household socioeconomic composition does not account for the residual conditional contrast." Do not write "SES does not explain the home-language gap."

## Next phase (proposal, not frozen)
NB22: order-invariant (Gelbach 2016) decomposition of the NB15 common-sample attenuation A→D into ESCS (and component) block, grade block, gender and school FE, per PV and replicate with paired variance; report grade block separately as potentially post-treatment and a no-grade path. Freeze specification and test family before execution. In parallel, authenticate national home-language codes (897/898/899/900; 671/687/690/705) from national questionnaires/codebooks before any disaggregated code-2 analysis.
