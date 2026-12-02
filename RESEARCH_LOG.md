# Research log

## 2026-12-01 — Initial design and repository setup
- Established the broader political economy research agenda and a provisional first paper.
- Proposed science proficiency as the primary empirical outcome; mathematics and reading as secondary outcomes.
- Proposed PISA 2018, 2022 and 2025, conditional on dataset and codebook availability and comparability.
- Identified socioeconomic gradients, language match and cross-cycle comparison as candidate analyses.
- Chose a mixed-methods approach with historical process tracing and documentary policy analysis.
- Set up a review branch rather than changing main directly.
- No microdata have been acquired or analyzed in this repository. No original results are claimed.
- Original protocol PDF and LaTeX source exist separately and should be imported unchanged.

## 2026-12-02 — Preliminary empirical phase and transition to documentary research
- Built and audited private Morocco-only student and school datasets for PISA 2018, 2022, and 2025; retained 20,659 student records and 536 school records across cycles. Data and aggregate execution outputs are stored in private Drive, not in GitHub.
- Completed notebooks 01–11, including national benchmarks, socioeconomic gradients, assessment-language interactions, school and school–grade fixed effects, historical rescaling, and response-cell reweighting.
- Notebook 11 required correcting Morocco's international identifier prefix. Execution output indicates complete one-to-one matching; rerun the exact committed version to record all additional diagnostic fields.
- Preserved original protocol v0.1 in `protocol/morocco_education_research_protocol_v0.1.tex` (commit 897159d).
- Recorded preliminary estimates and counterevidence in `analysis/PRELIMINARY_FINDINGS.md` (commit b46c04b).
- All post-inspection analyses are exploratory; cycle-specific variance guidance, official benchmark source checks, language-administration documentation, and final reproducibility checks remain pending.
- Next: construct a primary-source corpus and literature review for the institutional and diplomatic component, following the original protocol. Do not infer policy causation from assessment-language associations.

## Entry template
Date | decision or activity | rationale | sources / commit | limitations | next action.
