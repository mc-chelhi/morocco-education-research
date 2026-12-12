# Notebook 22 execution review — 12 December 2026
Run outputs/audit/validation_22/20261212T225106322716Z (Drive 1_WkToUUDVWM1pDnUOm3xAlj5Jma3cvL4). Six outputs reviewed. Python 3.13.18, numpy 2.4.6, pandas 2.2.3. 234 decomposition rows, 66 covariate-difference rows, diagnostics empty, 9/9 planned tests. Three aggregate CSVs retained in nb22_20261212/. No independent microdata rerun.

## Execution and arithmetic checks
- Zero errors implies all twelve reproduction gates passed (NB15 A-common, C_gender, D; NB21 C_components; tol .0006): A-common 47.62/35.34/46.47, D 13.46/10.14/22.71, no_school full 17.10/11.27/25.12, components full 12.51/10.26/19.27.
- Per-PV/replicate identity asserted in the notebook; pooled identity base − full = Σ contributions holds to 8e-13 in all 36 year×domain×path cells.
- Recomputed se² = sampling + imputation variance, CIs, normal p-values and Holm (nine tests): zero discrepancies. Support identical to NB21.

## Results — science (points; share of A-common gap)
P1 primary (ESCS, grade, gender, school FE), 2018 / 2022 / 2025:
- Unadjusted 47.62 / 35.34 / 46.47; adjusted 13.46 / 10.14 / 22.71; attenuation 34.15 / 25.20 / 23.76 (72% / 71% / 51%).
- Grade 25.74 / 21.73 / 20.39 (54% / 61% / 44%); Holm p < .001 in all three cycles.
- School FE 8.91 / 4.05 / 4.26 (19% / 11% / 9%); Holm .000 / .132 / .242.
- ESCS 0.19 / 0.08 / 0.08 (≤0.4%); Holm 1 / 1 / 1.
- Gender −0.69 / −0.66 / −0.97 (descriptive; adjustment slightly widens gap).
4/9 planned tests reject (grade ×3, school 2018).

Bracketing paths (descriptive):
- No grade: school block absorbs 26.50 / 18.99 / 18.31; ESCS 0.27 / 0.06 / 0.08; adjusted gap 21.20 / 16.48 / 28.60.
- No school FE: grade 30.54 / 24.51 / 22.17; ESCS 0.61 / 0.12 / 0.10 (upper 95% ≤ 1.27).
- Components (NB21 sample): SES block 1.86 / 1.83 / 1.51 (4% / 5% / 4%; intervals exclude zero), grade 24.52 / 20.22 / 19.43, school 8.43 / 3.62 / 2.70.
Mathematics and reading: same ordering in every cycle and path (grade 17.6–35.0 points; school 4.3–11.0 with grade; ESCS ≤ 1.1; components ≤ 2.7). Descriptive only.

## Covariate group differences (code 2 minus code 1, final weight, replicate SEs)
- ESCS: +0.26 [0.13, 0.39] / +0.05 [−0.07, 0.17] / +0.02 [−0.08, 0.12]. Little or no composite SES difference.
- Components (SD units): PARED(INT) −0.02 / −0.06 / −0.07 (CIs include 0); HISEI +0.36 / +0.17 / +0.18; HOMEPOS +0.18 / +0.16 / +0.16. Opposite-signed components offset in the composite.
- Grade shares: code 2 lower in grade 7 (−13.4 / −14.0 / −11.0 pp) and grade 8 (−15.2 / −11.6 / −15.4 pp), higher in grade 11 (+7.4 / +5.6 / +5.4 pp). Code-1 reporters are substantially over-represented below the modal grade.
- Gender: code 2 has 7.6 / 10.5 / 10.1 pp fewer students coded 2.

## Interpretation
1. Household SES, however specified (composite, components, with or without school FE), accounts for at most ~2 points (≤5%) of the raw reported other-language contrast in any cycle or domain. The SES-confounding explanation of the H2 contrast receives no support in these data, subject to SES measurement error.
2. The dominant accounting correlate is grade: about half to three-fifths of the raw science contrast aligns with code-1 reporters being more often in grades 7–8. Grade position in PISA reflects late entry and grade repetition, which can themselves follow earlier low achievement. Grade is therefore a marker or potential pathway, not an explanation; it relocates the question to why code-1 reporters are more often below the modal grade.
3. Grade and school are entangled (lower- vs upper-secondary institutions): when grade is omitted, the school block absorbs nearly all its share. The school contribution beyond grade is distinguishable from zero only in 2018.
4. Residual contrasts after grade and school (13.5 / 10.1 / 22.7) remain unexplained. Candidate rival explanations, none tested here: reporting semantics of ST022 (generic Arabic vs Moroccan Arabic, possibly varying with age/grade), unmeasured linguistic or territorial factors, within-school selection.
5. Accounting decomposition of associations conditional on the specified full model; not mediation, not causal allocation. Shares are not comparable across cycles (populations 97.5% / 78.3% / 47.7% of weighted survey). Code contrast remains a reported-category contrast; 2022/2025 released labels verified (M01/M03), 2018 labels and national wording unverified [corrected 2026-12-12].

Bounded manuscript statement: "In an order-invariant decomposition, household socioeconomic status accounts for at most about two points of the unadjusted reported other-language contrast in any cycle. The largest share of the attenuation is associated with grade composition: students reporting the test language at home are more often enrolled below the modal grade. Because grade position may itself reflect earlier achievement and repetition, this is an accounting association rather than an explanation."

## Next phase (proposal, not frozen)
NB23 grade-pathway audit, frozen before outcomes: (a) descriptive code-by-grade and code-by-repetition (REPEAT / cycle-specific grade-repetition index, availability to be audited) distributions; (b) contrast heterogeneity by grade stratum, primary in modal grade 10 (and 10–11), with school FE where support allows; (c) repetition replacing grade as a sensitivity. In parallel, authenticate national home-language codes and ST022 national wording, which bears directly on the reporting-semantics explanation.
