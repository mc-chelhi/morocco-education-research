# Preliminary empirical evidence register — 2026-12-02

Status: exploratory, internal working results, not peer reviewed. The original protocol (v0.1, 1 December 2026) is retained separately. All values below are transcribed from aggregate outputs in the private Google Drive project `outputs/audit/`; these are not independently reproduced in this repository. Raw or individual-level data must not be committed. PISA 2025 variance calculations are provisional pending cycle-specific technical documentation. All reported intervals use the preliminary method, not final publication-ready inference.

## Core results and source register

| Question | Estimate | Preliminary 95% CI (where applicable) | Output |
|---|---:|---|---|
| 2018 national science mean | 376.60 | — | PISA_cross_cycle_benchmarks.csv |
| 2022 national science mean | 365.40 | — | PISA_cross_cycle_benchmarks.csv |
| 2025 national science mean | 357.98 | — | PISA_cross_cycle_benchmarks.csv |
| 2018 relative ESCS gradient (per within-cycle SD) | 16.95 | 13.45, 20.44 | PISA_cross_cycle_grade_adjusted_models.csv |
| 2022 relative ESCS gradient | 15.58 | 10.57, 20.58 | PISA_cross_cycle_grade_adjusted_models.csv |
| 2025 relative ESCS gradient | 22.57 | 17.61, 27.52 | PISA_cross_cycle_grade_adjusted_models.csv |
| 2018 rescaled ESCS gradient (2022 reference scale, per unit) | 11.91 | 9.38, 14.44 | PISA_2018_2022_rescaled_escs_gradients.csv |
| 2022 ESCS gradient (2022 reference scale, per unit) | 11.53 | 7.83, 15.23 | PISA_2018_2022_rescaled_escs_gradients.csv |
| 2022 French–Arabic association, national grade-adjusted interaction, at reference ESCS | -32.71 | -42.19, -23.23 | PISA_cross_cycle_grade_adjusted_models.csv |
| 2025 same specification | -52.55 | -59.08, -46.02 | PISA_cross_cycle_grade_adjusted_models.csv |
| 2022 same-school-and-grade language gap, at reference ESCS | -5.21 | -16.98, 6.57 | PISA_school_grade_and_home_language_models.csv |
| 2025 same-school-and-grade language gap | -33.59 | -43.90, -23.27 | PISA_school_grade_and_home_language_models.csv |
| 2022 within-cell French minus Arabic ESCS gradient (per within-cycle SD) | 15.72 | 5.46, 25.99 | PISA_school_grade_and_home_language_models.csv |
| 2025 within-cell gradient difference | 15.59 | 8.20, 22.97 | PISA_school_grade_and_home_language_models.csv |
| 2022 reported other vs test home language, Arabic assessment only, ESCS and grade adjusted | 11.19 | 4.69, 17.69 | PISA_school_grade_and_home_language_models.csv |
| 2025 same specification | 25.03 | 18.21, 31.85 | PISA_school_grade_and_home_language_models.csv |
| 2025 science difference, ESCS missing minus observed | -34.50 | -41.82, -27.19 | PISA_2025_escs_missingness_science.csv |
| 2025 response-reweighted national grade-adjusted language gap at reference ESCS | -52.32 | -58.98, -45.67 | PISA_2025_missingness_sensitivity_models.csv |
| 2025 response-reweighted minus complete-case language gap | 0.23 | -0.53, 0.99 | PISA_2025_missingness_sensitivity_models.csv |

## Data and provenance
- 2018: 6,814 student records, 179 school records; 2022: 6,867 and 178; 2025: 6,978 and 179. Separate repeated cross-sections. All three processed manifests record source checksums, processed checksums, and no unmatched school records.
- All nine national proficiency point estimates match rounded reference values stored in notebook 08. Independently verify published OECD tables and edition details before submission.
- Historical rescaling archive README explicitly documents 2018 trend ESCS on the 2022 scale. Notebook 11 initially failed due to country-prefixed IDs. User executed a corrected version; output reports 6,814 matched, zero unmatched/unused, 83 missing trend ESCS. The output lacks the newest explicit identifier-set diagnostics. Re-run committed notebook 11 before publication to establish exact reproducibility.
- 2022 SAS format file maps 493 to French and 500 to Arabic in the assessment-language format; 2025 uses fra/ara. 2018 only one assessment language code, so no within-cycle contrast is identifiable.
- French assessment weighted share: 20.65% in 2022; 46.68% in 2025. Grade placement differs substantially by assessment language. Not equivalent to classroom medium or policy exposure.
- Same-school-grade comparisons represent 19.10% of weighted full 2022 sample and 20.87% of weighted full 2025 sample. Stronger cell-support sensitivity restricts these further.
- 2025 weighted ESCS missingness 7.84%; reweighting by grade, assessment language and science PV strata changes national interaction-model gap by only 0.23 points. Conditional response weighting does not resolve unobserved ESCS selection.

## Interpretation discipline and unresolved work
- Positive ESCS association is supported descriptively. Similar common-scale 2018/2022 gradients do not prove no change. Relative 2025 gradient is numerically higher, but cross-cycle tests and common-scale compatibility remain unresolved.
- Assessment-language gaps and interactions are associations, not causal estimates of French instruction, linguistic reform, colonial history, or funding.
- The reported other-language result among Arabic-assessed students is counterevidence to a simple universal mismatch penalty. Verify national question wording and codebook; avoid conflating questionnaire and cognitive assessment language.
- Within-school-grade fixed effects do not eliminate track/classroom selection, prior achievement, or measurement differences. Do not generalize restricted-sample estimates without evidence.
- All regression specifications added after data inspection are exploratory, not preregistered confirmatory analyses.
- Verify OECD cycle-specific variance/scale-linking guidance, national administration and language assignment, benchmark sources, ESCS scale comparability, and the original protocol's primary/secondary analysis commitments. Consider mathematics and reading as secondary checks before publication, not as a search for significant outcomes.
- Final tables/figures and manuscript remain pending. Next phase: bounded documentary analysis and literature review, keeping historical mechanisms separate from the survey associations until supported by evidence.
