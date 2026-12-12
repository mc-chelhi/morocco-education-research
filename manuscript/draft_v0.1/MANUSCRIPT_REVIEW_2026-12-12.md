# Full review of working manuscript (R05 + author correction, branch head) — 12 December 2026

**Scope.** All nine sections, abstract, T01–T08, F01–F04 and figure data files in `manuscript/draft_v0.1/` at branch head (identical to R05 `7d92de7` except the author name). Read in full. Checked against executed notebook outputs (NB12–22), the research log and gate register v0.10. Mechanical checks: 65 cited keys, 0 unresolved, 5 bibliography entries uncited (`noauthor__2011`, `noauthor__2019`, `ministry_of_economy_and_finance_signing_2024`, `centre_des_archives_diplomatiques_de_nantes_mission_nodate`, `ministere_de_leducation_nationale_du_prescolaire_et_des_sports_referentiels_nodate`). No PDF rebuild (biber unavailable in this workspace). Citation content was not re-verified; R02 registers stand.

**Overall assessment.** A careful, honest working draft. The historical and diplomatic sections (4–5) are the strongest: precisely sourced, explicit about evidentiary status, and resistant to overclaiming. The survey methods are sound in design (all PVs, replicate weights, common samples, paired changes, pre-declared Holm families). The draft is not yet submittable, for six reasons, in priority order below. The most consequential is that the H2 interpretation is now out of date and the paper's main conceptual gap (diglossia and grade progression) sits exactly where the new evidence points.

---

## Major issues

### M1. H2 interpretation is superseded by NB21–NB22 (must revise)
The draft says the home-language contrast "become[s] smaller after adjusting for ESCS and grade" (Sec. 7) and implies socioeconomic adjustment is part of the story. NB22 shows the attenuation is almost entirely grade and school, not SES:

| Science, P1 decomposition | 2018 | 2022 | 2025 |
|---|---|---|---|
| Unadjusted (A-common) | 47.62 | 35.34 | 46.47 |
| Adjusted (D) | 13.46 | 10.14 | 22.71 |
| Grade | 25.74 | 21.73 | 20.39 |
| School FE | 8.91 | 4.05 | 4.26 |
| ESCS | 0.19 | 0.08 | 0.08 |
| Gender | −0.69 | −0.66 | −0.97 |

ESCS ≤0.61 without school FE; components ≤1.86. Code-1 reporters are ≈25–29 pp more often in grades 7–8. Affected text: abstract, Sec. 6 (methods for NB21/22 absent), Sec. 7.2, Sec. 8.2, Sec. 9. Replacement text is in the Appendix below.

### M2. The manuscript lags three executed, reviewed notebooks
- **NB19** (executed, reviewed 3 Dec): conditional 2025 relative-rank contrasts, 1/4 Holm rejections (2025–2018 grade+school-FE rank slope +2.37 [1.02, 3.73], Holm .0023), plus coverage scenarios. The draft still says "no formal 2025 comparison is undertaken" (Sec. 6, 7.3), "formal 2025 trend comparisons are deferred" (abstract) and "formal 2025 trend inference remains deferred" (Sec. 9). These are now inaccurate. H3 wording in the abstract ("None of three … rejects") is true of NB16 only.
- **NB21, NB22**: see M1.
Integrate all three in one revision pass, with traceability rows added to `RESULTS_TRACEABILITY`.

### M3. Missing conceptual frame: Arabic diglossia, Darija and Amazigh
The paper concerns language and learning in Morocco but never mentions Darija, diglossia or the position of Amazigh-speaking students; Amazigh appears only as a constitutional fact. This matters theoretically and empirically:
- **Theory.** Standard Arabic is not a first home language for most Moroccan children, so "home–test language match" in an Arabic-assessed sample is conceptually ambiguous. The H2 framing in Sec. 2 ("home–assessment language match") needs to engage this before the reader meets a positive "mismatch" contrast.
- **Empirics.** Code 1 in the Arabic sample corresponds to home code 500 (generic Arabic); code 2 is mostly Darija and Amazigh (released labels: 897/898 in 2022, 671/705 in 2025; 2018 labels unverified) [corrected 2026-12-12]. A reporting-semantics account (students choosing "Arabic" versus "Moroccan Arabic") is a leading rival explanation of the residual contrast and is consistent with, but not demonstrated by, the grade pattern.
- **History.** Sec. 4 traces Arabic/French arrangements; Amazigh institutionalisation (e.g. creation of IRCAM and introduction of Amazigh teaching in the early 2000s, dates to verify) is absent.
Candidate literature to verify and assess before citing: Ferguson (1959) on diglossia; Saiegh-Haddad's work on diglossia and early reading in Arabic; Ennaji (2005) on multilingualism and education in Morocco; Laitin, Ramachandran and Walter (2019) on colonial language legacies and learning in Cameroon (directly relevant to the paper's colonial-legacy framing).

### M4. Grade progression is now the central empirical finding but has no conceptual or historical home
The draft mentions grade placement as a control and Lucas (2001) briefly. NB22 makes grade the dominant accounting correlate of the H2 contrast, and NB14/18 show grade absorbs most of the ESCS gradient. Sec. 4 already cites the INE evaluation's on-time progression shortfalls (2000–2013) but never connects them to the survey results. This is the paper's best opportunity for genuine integration between its two halves: expansion of access (coverage 64→87%) combined with delayed progression is a documented institutional pattern *and* the strongest survey correlate. Requires (a) a short literature subsection on grade repetition and over-age enrolment, (b) a Sec. 8 paragraph linking progression to both H1 attenuation and H2, (c) NB23 before any stronger claim. Keep non-causal: grade position may follow earlier low achievement.

### M5. Statistical status language is not submission-ready
"Candidate" SEs/intervals (9 uses), Notebook references in tables and text (13), and "remains outstanding/unverified" process language (16 instances) are appropriate for a working register, not a journal article. Either clear gate G03 (2018 international and 2025 variance conventions, estimand-specific SEs) or state once in Methods that intervals use the documented BRR/Fay procedure, with remaining reconciliation reported in a supplementary validation appendix. Replace notebook citations with a replication appendix that maps tables to scripts.

### M6. Two papers in one; integration is asserted rather than demonstrated
≈3,050 words of history/diplomacy (Secs. 4–5) and ≈2,600 of survey methods and results (Secs. 6–7) meet only in Sec. 8, which itself concedes integration is "interpretative rather than causal". A reviewer will ask what each half contributes to the other. Options: (a) keep the joint design and make progression/inclusion the explicit bridge (M4); (b) split into a historical-institutional article (Secs. 4–5, P1/P2) and a quantitative article (H1–H3, with the NB19–NB23 material). Option (b) would also resolve the length problem (≈9,600 words of prose, ≈11,200 including tables and markup, before revisions). This is an author decision.

---

## Section notes

- **Abstract.** Update the H2 and 2025 sentences (Appendix). "20,659 assessed student records" verified (6,814 + 6,867 + 6,978).
- **1 Introduction.** Clear and well-bounded. The central question is double-barrelled; consider stating the two sub-questions separately. The 23% Level 2 figure matches T04 (22.85%).
- **2 Literature.** Strong on historical institutionalism and policy transfer; thin on language-and-learning research outside Morocco and on diglossia (M3), grade repetition (M4). The H2 statement should anticipate the diglossia ambiguity.
- **3 Research design.** Good. Corpus counts are consistent with T01.
- **4 Historical background.** Best-written section. Spanish zone and Tangier gaps are acknowledged appropriately. Add Amazigh institutionalisation (M3). The 1999–2013 progression evidence is a natural bridge for M4.
- **5 Diplomacy.** Precise and appropriately cautious. The ASTRE table discrepancy (81.5 vs printed 80.5) is correctly flagged. Duration discrepancy for Education 2026 flagged. Keep.
- **6 Methods.** Dense. Add NB19 rank-contrast methods, NB21 component specification and NB22 decomposition (Appendix A2). Move support thresholds and sentinel handling to a supplement.
- **7 Results.** Update 7.2 (Appendix A3) and 7.3 (NB19). Add proposed T09 (Appendix A4). The first paragraph of 7.2 currently implies ESCS contributed to attenuation; it did not.
- **8 Discussion.** Replace the H2 sentences in 8.2 (Appendix A5). Policy implication 1 (monitor access, progression and learning jointly) is now directly supported by NB22 and should cite it.
- **9 Limitations/conclusion.** Update the "formal 2025 trend inference remains deferred" sentence and add the H2 decomposition sentence.

## Presentation and integrity items
1. Hedging density: 25 "does not establish/demonstrate/identify" constructions plus many "not evidence of" clauses; nearly every paragraph ends with a disclaimer. Consolidate standing caveats in Methods ("interpretive rules") and Limitations; keep only claim-specific qualifiers inline.
2. F02 milestone labels include internal register codes and retrieval notes ("DOC036; Prior OCR; fresh retrieval failed"). Replace with source type only; move retrieval status to the supplement.
3. Table source notes cite notebooks; move to the replication appendix.
4. Remove or cite the five uncited bibliography entries.
5. Author name was changed from Simo to Mohamed Chelhi at the author's request; check CITATION.cff and `README.md` (still "Simo Chelhi" on main) for consistency.
6. Add standard statements before submission: data availability (OECD public-use files; no microdata redistributed), code availability, funding, competing interests, and use of AI tools in drafting and analysis if the target journal requires disclosure. The log documents extensive AI assistance.

## What not to change
The bounded treatment of P1/P2, the refusal to infer causal links from history or financing to PISA, preservation of null results, and the distinction between assessment language, questionnaire language, home language and instruction are real strengths. Keep them while trimming repetition.

## Prioritised revision sequence
1. Integrate NB19, NB21, NB22 (M1, M2), with traceability rows. Low effort, high necessity.
2. Add the diglossia/Amazigh frame and grade-progression literature (M3, M4), with source verification.
3. Run NB23 (grade pathway) and authenticate national language codes and ST022 wording before strengthening any H2 interpretation.
4. Decide joint paper vs split (M6) and target journal; then R06 editorial pass (hedging, process language, length).
5. Resolve G03 or move validation to a supplement (M5); add statements; rebuild and specialist review (R07).

---

## Appendix — proposed replacement text (not yet applied to .tex)

### A1. Abstract (replace the two sentences beginning "Among students receiving…" and "None of three…")
> Among students receiving both Arabic cognitive assessments and Arabic questionnaires, students reporting another home language score higher than those reporting the test language in all three cycles. In an order-invariant decomposition, household socioeconomic status accounts for at most about two points of this contrast, whereas grade composition accounts for the largest share of its attenuation; the remaining adjusted contrast is not explained by the measured covariates. One of four conditional relative-rank comparisons involving 2025, and none of three harmonised 2018–2022 socioeconomic comparisons, rejects after Holm adjustment.

### A2. Methods, end of "Specifications and interpretation" (new paragraph)
> To examine which covariates account for the attenuation of the H2 contrast, the unadjusted and fully adjusted common-sample models are compared using the order-invariant decomposition of \textcite{gelbach_covariates_2016}. The difference between the unadjusted and adjusted contrasts is partitioned exactly into contributions from the socioeconomic, grade, gender and school-membership blocks, each equal to the group difference in that block's fitted contribution. Contributions are estimated for every plausible value and replicate weight and pooled as above. Because the allocation depends on the blocks included, specifications omitting grade, omitting school fixed effects, and replacing ESCS by parental education, occupational status and home possessions are reported as bracketing sensitivities. A single Holm family covers the socioeconomic, grade and school contributions to the science contrast in each cycle. The decomposition is an accounting of associations conditional on the specified model, not a mediation analysis. Grade position may itself reflect earlier achievement and progression.

(Requires bibliography entry: Gelbach, J. B. (2016), "When do covariates matter? And which ones, and how much?", *Journal of Labor Economics* 34(2), 509–543. Verify details before adding.)

### A3. Results 7.2 (replace "The unadjusted differences are substantial and become smaller after adjusting for ESCS and grade…" through "…do not reverse their direction.")
> The unadjusted differences are substantial and are largely attenuated by adjustment. Table~\ref{tab:h2_decomposition} shows that this attenuation is associated mainly with grade composition and, in 2018, school membership, and only negligibly with household socioeconomic status. Grade accounts for 25.7, 21.7 and 20.4 points of the science contrast, and school fixed effects for 8.9, 4.1 and 4.3 points; ESCS accounts for less than 0.2 points in every cycle (Holm-adjusted $p=1$). Students reporting the test language are approximately 25--29 percentage points more often enrolled in grades seven or eight. Socioeconomic contributions remain below 0.7 points when school fixed effects are omitted and below 2 points when ESCS is replaced by its components. Replacing ESCS by its components or adding quadratic terms in the fully adjusted model changes the contrast by less than one point. Mathematics and reading show the same ordering. The fully adjusted candidate intervals exclude zero.

### A4. Proposed Table T09 (after T06)
```latex
\begin{table}[htbp]
\centering\small
\caption{Order-invariant decomposition of the reported other-language science contrast (T09)}
\label{tab:h2_decomposition}
\begin{tabular}{@{}lrrr@{}}
\toprule
Component & 2018 & 2022 & 2025 \\
\midrule
Unadjusted contrast (common sample) & 47.62 & 35.34 & 46.47 \\
Fully adjusted contrast & 13.46 & 10.14 & 22.71 \\
\midrule
Attributed to grade & 25.74 & 21.73 & 20.39 \\
Attributed to school fixed effects & 8.91 & 4.05 & 4.26 \\
Attributed to ESCS & 0.19 & 0.08 & 0.08 \\
Attributed to gender & $-0.69$ & $-0.66$ & $-0.97$ \\
\midrule
ESCS, no school fixed effects & 0.61 & 0.12 & 0.10 \\
ESCS components block (component sample) & 1.86 & 1.83 & 1.51 \\
\bottomrule
\end{tabular}
\par\smallskip
\begin{minipage}{0.97\linewidth}
\footnotesize Gelbach decomposition; contributions sum exactly to the difference between unadjusted and adjusted contrasts. Holm family of nine (grade, school, ESCS $\times$ three cycles): grade $p<.001$ in each cycle; school $.000$, $.132$, $.242$; ESCS $1.000$. Accounting decomposition of associations, not mediation; grade may reflect prior achievement. Samples as in Table~\ref{tab:home_contrasts}; component sample 6,305/5,098/2,433.
\end{minipage}
\end{table}
```

### A5. Discussion 8.2 (insert after "…not an inference of proficiency from language labels.")
> The decomposition sharpens this interpretation. Household socioeconomic status, however measured, accounts for almost none of the positive reported other-language contrast. The largest share of the contrast is associated with grade composition: students reporting the test language at home are more often enrolled below the modal grade. This pattern is consistent with several explanations that the present data cannot distinguish, including earlier learning difficulties and grade repetition, differences in how students interpret home-language categories in a diglossic setting, and unmeasured territorial or linguistic factors. Grade position is therefore better understood as a marker of educational progression than as an explanation of the contrast.

### A6. Conclusion (replace "…formal 2025 trend inference remains deferred.")
> The harmonised 2018--2022 comparisons do not establish a significant change after multiplicity adjustment, and only one of four conditional relative-rank comparisons involving 2025 rejects. The reported other-language contrast is not accounted for by household socioeconomic status; its strongest measured correlate is grade progression.
