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

## 2026-12-03 — Cross-literature consolidation
- Completed six accessible foundational reviews (Segalla, Aron, Castagnos, Abou Haidar, Zakhir & O'Brien, Chakrani et al.); Taif full text pending.
- Consolidated 154 evidence records with their original qualifications, nine candidate mechanism rows, and research-question readiness into `literature/synthesis/`.
- Provisional contribution is corpus-specific; further novelty search, source triangulation and PISA validation required. H2 direction remains unspecified in v0.1; exploratory models remain exploratory.
- Prior reading note identifies 2014 BIOF agreement and 2013–14 pilot; next phase is systematic primary-source coding. No new causal claims, statistical estimates or policy verification in this consolidation. Original protocol, bibliography, and main unchanged.

## 2026-12-03 — Primary-source investigation 01
- Read full official French text of the 2014 BIOF agreement, coded eight article-level records; checked 2003 convention article 21 and 2016 Senate report section II.A; located 2017 framework and ASTRE annex for next review.
- Registered DOC001–DOC004 and EV001–EV011; explicitly distinguished commitments, retrospective statements, reported implementation, and acquisition leads. No claim of unilateral imposition or measured learning effects. Moroccan edition, action plans, steering minutes and actual delivery remain unresolved.
- Next: full 2017 agreement and ASTRE annex analysis. Protocol and bibliography unchanged.

## 2026-12-03 — Primary-source investigation 02
- Read 2017 education framework agreement and full ASTRE annex, AFD project page and two-page Adelante evaluation summary dated 26 May 2023 (both page images inspected). Coded AST01–AST18, 20 finance/indicator observations; updated DOC004 and added DOC005–DOC006, EV012–EV018.
- Distinguished original EUR 80.5m allocation from amended reported components totaling EUR 81.5m despite unchanged headline; no silent correction. Evaluation reports budget 100%, investment <5%, assistance 99% disbursement and limited sector contribution. Preserve grant non-objection vs loan indicators, domestic financing and implementation counterevidence.
- Original signed finance contracts, amendment no.2, full matrix/evaluation, Moroccan gazette and actual closure remain pending. No causal effect or policy control claim. Next: 1999 Charter and 2011 Constitution; protocol and bibliography unchanged.

## 2026-12-03 — Primary-source investigation 03
- Targeted coding of 1999 Charter and 2011 Constitution (Arabic reproduction and official French translation). Added DOC007–DOC009, EV019–EV023, 18 provision-level records and 12 target/baseline rows. Article 114 anticipates science-language alignment and Arabic-medium university options; article 5 recognizes Amazigh as official language. Distinguish domestic policy antecedent from implementation and diplomatic causation.
- Charter local PDF extraction garbled, HCP link and web screenshots failed; alternate dated institutional PDF text used. Arabic original gazette scan not independently inspected. French constitutional pp.1904/1908 visually checked. Next: 2014 Charter evaluation and 2015–2030 Strategic Vision. Protocol, bibliography and main unchanged.

## 2026-12-03 — Primary-source investigation 04
- Targeted review of the 184-page INE Charter evaluation from Zotero; 16 evidence records and 92 quantitative rows, DOC010 and EV024–EV026. Table 24 visually checked; preserve synthetic on-time cohort estimates, distinct inequality metrics and PNEA coverage discrepancy. Report date per bibliography; PDF metadata April 2015. No exhaustive review or external statistical validation claimed.
- Next: Strategic Vision 2015–2030; acquire original PNEA/IEA evidence and methodological sources. Original protocol, bibliography and main unchanged.

## 2026-12-03 — Primary-source investigation 05
- Targeted review of French Strategic Vision 2015–2030 from Zotero; DOC011, EV027, 16 evidence records and 12 targets/horizon records. Figures 4–6 visually checked. Source explicitly cites INE diagnosis, defines partial language alternation, and phases French/English modules while retaining Arabic principal medium. Calendar equivalents derived, not statutory deadlines or achieved targets.
- Reviewed equity, public/private education, pedagogy and financing proposals; no causal or legal violation claims. Publisher URL not reopened, original Arabic edition and actual implementation unverified. Next: Law 51.17 (Arabic and official French edition) and implementing regulations. Protocol, bibliography and main unchanged.

## 2026-12-03 — Primary-source investigation 06
- Extracted both Law 51.17 editions from Zotero, visually read key Arabic gazette pages and checked official French text. Added DOC012–DOC015, EV028–EV031, 16 evidence records and 8 statutory-target rows. Distinguish whole-subject/module authorization, Arabic principal medium, multilingual staff, free public education, and Articles 31/58/59 timing. No assertion of an exact implementation deadline or legal violation.
- Located Council opinions on draft language-engineering decree; full PDFs and final regulatory status pending; indexed summaries are not enacted text. Next: examine opinions and implementing regulations, then Roadmap. Protocol, bibliography and main unchanged.

## 2026-12-03 — Primary-source investigation 07
- Official Council metadata and BO 7351 annual-report excerpts corroborate referral chronology and criticism of draft linguistic-engineering decree 2.21.448. Standalone opinions inaccessible; report screenshots failed. Historical unissued status recorded, current enactment not verified.
- Registered DOC016–DOC017, updated DOC014–DOC015, EV032–EV037 and 11 bounded evidence records. Verified 2026 Law 59.21 articles 74–75 on original gazette page; no causal link to earlier PISA. Law 59.24 located in same BO; substantive review pending.
- Next: targeted 2026 legislation analysis, then Roadmap and 2024 funding. Original protocol, bibliography and main unchanged.

## 2026-12-03 — Primary-source investigation 08
- Targeted review of official Ministry of Justice and education ministry PDF extracts for laws 59.21/59.24; coded NEW01–NEW20, updated DOC017, added DOC018 and EV038–EV039. Gazette direct reopening and screenshots failed; extracted official text used, no new visual verification claimed.
- Distinguished language experimentation, sector and treaty-school arrangements, higher education oversight, research structures and separate transitional clocks. Both laws postdate PISA 2025. No confirmed 2.21.448 regulation or actual implementation claimed. Next: Roadmap 2022–2026, then March 2024 AFD financing. Original protocol, bibliography and main unchanged.

## 2026-12-03 — Primary-source investigation 09
- Targeted official Roadmap review (p.7 screenshot verified; pp.13/15 failed), ministry programme page and dated World Bank feature. INE evaluation and methodology indexed excerpts only, full PDFs inaccessible; Ibrahim et al. working paper abstract only. Added DOC019–DOC024, EV040–EV046, 14 evidence records and 45 quantitative observations. Distinguish targets, conformity, coverage and reported learning estimates; no PISA linkage or final target evaluation.
- Next: March 2024 AFD Roadmap financing, then primary-source synthesis and empirical validation. Protocol, bibliography and main unchanged.

## 2026-12-03 — Primary-source investigation 10
- Verified credit conclusion 15 Dec 2023, decree approval 1 Feb 2024, French gazette publication 15 Feb 2024 and ceremonial March 18 event. Registered DOC025–DOC031, EV047–EV053, 13 evidence records and 13 finance/indicator observations. AFD targets and disbursement matrix description, 2024 budget commitment, bilateral declaration summaries and June 2026 implementation notice coded.
- Contract annex, actual matrix, tranche data, original declaration and underlying collège study unavailable. Screenshots failed; official extracted decree/budget text and indexed MEF/AFD descriptions used. Preserve differing four/five-year durations. No causal claim, new empirical models or protocol/bibliography/main changes. Next: primary-source synthesis and evidence audit, historical acquisition priorities and PISA provenance/variance verification before manuscript drafting.

## 2026-12-03 — Contemporary documentary synthesis v0.1
- Consolidated ten saved documentary notes, 31 document/edition rows, 150 existing structured records plus four narrative-derived companion BIOF rows, 202 quantitative/target records, and 53 chronologically sorted timeline entries. Added nine mechanisms, 17 audit discrepancies, nine acquisition priorities. Unique IDs and registered references checked; overlap flagged; original underlying sources not independently revalidated.
- Prioritize independent OECD PISA release/provenance verification before manuscript claims; 2025 remains provisional. Historical 1957/1972 and colonial originals pending. No new empirical model or protocol/bibliography/main changes; original source notes, inventory and timeline preserved. Synthesis in `policy/synthesis/`.

## 2026-12-03 — Independent empirical validation 01
- OECD release FAQ/database and 2025 Morocco country note independently corroborate release on 8 September 2026; final technical report expected 2027. All nine stored rounded achievement means and sample counts corroborated by OECD. Direct PUF gateway/draft technical ZIP failed; country-note screenshots failed. No fresh official archive comparison or exact release revision.
- Read private manifests and aggregate benchmark file. Independently rehashed six processed Parquet files and three raw school ZIPs: all nine matched manifest, all school ZIP members passed integrity. Raw student archive sizes match recorded inventory; their hashes not rechecked. Parquet reader absent, so no fresh microdata or uncertainty estimates. Registered 12 file rows and audit/benchmark comparison under analysis/validation. Preserve all cycles conditionally, and verify final method, language codes, ESCS and link error in Colab. No protocol, bibliography or main changes.

## 2026-12-03 — Independent empirical validation 02: Notebook 12 prepared
- Created `analysis/notebooks/12_independent_pisa_validation.ipynb`: 12 file hash/size checks, six raw ZIP CRC checks, optional separately downloaded OECD archive comparisons, fresh Parquet shape/ID/join and weight/PV checks, nine national mean and candidate SE estimates, raw language code frequencies and targeted metadata extraction. Unique timestamped aggregate-only output directory. 2018 science official rounded SE 3.0 independently located; other SE references deliberately blank pending source tables.
- Verified committed notebook JSON and empty outputs. Three analytic unit tests of the estimator function passed on synthetic arrays in local Python (not the full Colab notebook). Full execution on private PISA data pending; no new empirical results claimed. Candidate Fay=.5 remains subject to cycle-specific validation; no cross-cycle significance tests or raw-to-processed regeneration. Await aggregate audit files from Colab before interpreting. Protocol, bibliography, prior results and main unchanged.

## 2026-12-03 — Historical primary-source investigation 01
- Notebook 12 output directory absent on Drive; local Parquet dependency remains unavailable. Continued parallel historical work without claiming empirical validation.
- Located Moroccan BO 2451 ratifying 1957 convention and protocols, UNTS 857 no.12292 authentic 1972 convention and remuneration protocol, and French bill 300 (2007) explanation of 1984 succession. Targeted extracted text; screenshots failed. Reopened DOC002 arts.27 and relevant protocols. Added DOC032–DOC034, EV054–EV063, 13 evidence records. Distinguish May initialling and October signature, public-school staff and treaty institutions, legal succession and actual implementation. Original 1984 text and actual financial/property records pending.
- Contemporary synthesis v0.1 remains dated snapshot; protocol, bibliography, prior results and main unchanged. Next: bounded colonial primary-source acquisition and 1984 original, or Notebook 12 outputs if available.

## 2026-12-03 — Historical primary-source investigation 02
- Located original 1934 CAM French plan and BO 345 (1919) curriculum/exam orders; targeted extracted text inspected, screenshots failed. Added DOC035–DOC039, EV064–EV070 and 14 bounded records, including catalog-only/contents-only leads and contemporary BESM review distinct from original Bilan. No uncertain OCR timetable values or graph-derived counts entered. CAM advocacy numbers not validated enrollment rates. Distinguish national agency, colonial differentiation, exam language and classroom practice.
- Full 1920 Hardy article, DIP 1931 report and original 1945–50 Bilan pending. Arabic CAM edition and Spanish-zone sources not examined. Next: bounded original acquisition and independence transition; Notebook 12 remains pending unless outputs supplied. Contemporary synthesis unchanged, no protocol/bibliography/data/main changes.

## 2026-12-03 — Historical primary-source investigation 03
- Reopened DOC039, added DOC040–DOC047 and EV071–EV080, 16 bounded evidence records and 30 quantitative records. Original published 1959 gazette laws, contemporary press/chronicles and 1963 legal reproductions inspected as text; all screenshot attempts failed. 1957 conference report and Benhima original speech inaccessible. Preserved 1967 primary-language chronology conflict and recruitment arithmetic mismatch. Compulsory school law phased by region; no inference of uniform coverage.
- Extended endpoint to 1967 to distinguish doctrine and reported implementation. Notebook 12 output folder absent on Drive check; no new statistical results. Next: bounded 1970s–1990s Arabization and higher-education transition; 1984 treaty acquisition if accessible, then historical synthesis. Protocol, bibliography, prior synthesis and main unchanged.

## 2026-12-03 — Historical investigation 04
- Examined selected extracted text of AAN 1978, Chafiqi/Alagui 2011, World Bank 1982 proposal and 1991 completion report, 1997 country assistance review; all PDF screenshots failed. Original 1984 treaty inaccessible, indexed archival description only. Added DOC048–DOC053, EV081–EV090, 17 evidence records and 24 quantitative records. Distinguish Moroccanization from Arabization, general secondary science from originel exceptions, 1990 cohort milestone from uniform rollout; compare intended and reported training outputs and multilateral policy finance. Preserve 1989 loan reduction date conflict and differing target denominators.
- Notebook 12 folder absent; no new PISA calculations. Next integrate historical and contemporary evidence, audit limitations, then manuscript outline and remaining empirical validation. Protocol, bibliography, prior synthesis and main unchanged.

## 2026-12-03 — Integrated historical and institutional synthesis v0.1
- Consolidated the prior contemporary snapshot with HIST01–13, COL01–14, TR01–16 and ARZ01–17; 53 registered document/edition rows, 214 evidence records, 256 quantitative/target records and 90 timeline events. Verified unique IDs, CSV row widths, registered DOC references and mechanism matrix evidence links programmatically. Consolidation commit c72d1c6; prior registers retained. New timeline includes a planned 2027 endpoint, no invented dates. 154 literature records are separate, not independent corroboration.
- Added integrated synthesis and proposition assessment, nine mechanisms, revised discrepancy register (25 rows) and acquisition priorities (12 rows). Explicitly distinguished colonial French-zone evidence, domestic agency, partial 1984 treaty bridge, historical chronology conflicts, finance/implementation and PISA association boundaries. Updated prior acquisition/provenance statuses rather than overwriting historical snapshots. No original documents reopened, no new statistical calculations, no full systematic review or causal claims.
- Next: manuscript architecture and targeted acquisition/novelty work in parallel with Notebook 12 output audit, benchmark Level 2/quartile replication, design/metadata and final analysis. No changes to original protocol, bibliography, prior empirical results or main branch.

## 2026-12-03 — Manuscript architecture and empirical validation gates v0.1
- Reopened protocol, manuscript skeleton, integrated propositions/mechanisms, preliminary findings and existing audit. Added 9-section 9000-word working architecture, 17 mapped claims (documentary evidence IDs checked), 16 proposed displays/appendices, and nine validation gates. No manuscript results or new estimates. Preserve original LaTeX skeleton and bibliography; word allocation and proposed Holm approach are post-exploration planning, not protocol amendments.
- Read-only Drive outputs/audit listing returned no validation_12 folder (no pagination or warnings); execution elsewhere cannot be excluded. Notebook 12 output audit still pending; Level 2 and national quartile replication are separate required tasks. Next: obtain/run aggregate Notebook 12 outputs, targeted literature and source acquisitions, draft bounded historical/diplomatic sections. No main branch, raw data or protocol changes.

## 2026-12-03 — Targeted literature expansion and theoretical foundations v0.1
- Registered 21 literature/methodology records including previously registered Taif and OECD sources; English/French targeted web searches, access levels explicit (mostly abstracts/metadata; Zhang/Jin/Fan targeted HTML methods, OECD/CSEFRS pages). Mapped institutional theory, policy transfer, linguistic capital, stratification and educational production to HM01–09; no theoretical labels treated as empirical proof.
- Identified overlapping Morocco PISA studies including science, refined novelty to provisional mixed-methods/cross-cycle contribution. Zhang et al. report restricting home-language sample and averaging five PVs; OECD cautions against student-level averaging. Added sample-count reconciliation lead from CSEFRS landing page and distinct Angrist/Lavy cohort chronology. No full systematic review, new regression or claim of verified method of other studies beyond inspected text. Original bibliography and protocol unchanged; full-text acquisition and Notebook 12 remain pending.

## 2026-12-03 — Critical literature investigation LIT08: Angrist & Lavy (1997)
- Publisher metadata/abstract confirmed; full publisher/JSTOR PDF unavailable. Examined selected sections and appendix of third-party HTML/OCR transcription, checked broad findings against World Bank 2008 indexed summary (PDF screenshot failed). Added critical reading note and 20 quantitative/diagnostic observations AL01–20, with locators, status and limitations. Garbled tables not reconstructed; authenticate original pages before publication.
- Distinguish historical grade-six cohort switch (1983), subject curriculum chronology (1985–90), age/schooling exposure proxy, cohort interaction, OLS/IV assumptions, simultaneous promotion reform, wage selection and imprecise IV estimates. No new causal estimate, replication, PISA analysis or protocol/bibliography revision. Next: Taif or accessible Zhang full-text review, original sources and Notebook 12 validation.

## 2026-12-03 — Critical literature investigation LIT11/LIT15
- Taif official publisher access still restricted (EUR8/subscription); truncated abstract only, no full archival claims or purchase. Added access note and chronology comparison lead. Continued with Zhang/Jin/Fan 2024 open publisher HTML and PDF extracted Tables 1–4 via DNB; PDF screenshots failed.
- Added detailed methods note and 29 coded observations ZJF01–29. Flagged home-language claim vs printed model omission, unexplained sample difference of 143, five-PV averaging, unclear survey design, missing school-size values and model-specific N, ICC interpretation, conditional ESCS findings, and table/prose discrepancies. OECD general weighting/PV guidance reopened. No author-code verification, new data calculations beyond simple derived diagnostics, independent replication or causal claims. Preserve original literature register, bibliography, protocol and main branch. Next: acquire Taif through lawful access; critically review science-inclusive Bijou et al. and national sample/methodology sources; Notebook 12 remains pending (Drive not checked this step).

## 2026-12-03 — Critical literature investigation LIT17: Bijou, Liouaeddine & Bijou (2026)
- Retrieved official PDF extracted text via indexed page fragment; direct PDF/screenshot access failed. Reviewed methods, Tables 1–3 and limitations; registered 35 quantitative/diagnostic observations BLB01–35. Initial sample agrees with OECD N=6814/179; science ESCS .785 not significant as reported, math 2.235 significant. Preserve counterevidence; not same estimand as preliminary 2018 slopes. No table SEs or final model N.
- Flagged PV handling, covariate imputation, level weight and variance details, null/composite outcome ambiguity, missing fitted interaction specification, conditional/possibly endogenous covariates, multiple tests, and TEACHBEHA interpretation. OECD official 2018 weight scaling and index direction verified; Mang et al. abstract identified. Added post-inspection common-sample nested model comparison plan after validation, not protocol amendment. No new PISA calculation, replication, bibliography or main changes. Next: national CSEFRS PISA 2018 report and sample reconciliation, then targeted methodological validation. Notebook 12 status not rechecked.

## 2026-12-03 — Critical investigation LIT19: national PISA 2018 and sampling reconciliation
- Inspected targeted official national report/summary extracted text; PDF screenshots failed. Reopened OECD Annex A2 HTML table headings and Morocco rows. Registered 72 reported/derived observations. National 7218/180 selected, OECD 7011 sampled assessed+absent and 6814 assessed/179 schools; 197 response difference and 207 unresolved count difference. Separate population exclusions (8292, including 1743 foreign mission school students), four within-school exclusions and age coverage .643. No individual disposition inferred.
- Added national benchmark targets (science original ESCS slope12, R²6.4%, quartile gap44, Level2+31%), repetition, sector, geography, tutoring and limitations. These are published values, not new microdata estimates or independent replication; exact uncertainty/scale methods pending. G02 source definitions clarified, G03–04 and Notebook 12 pending; Drive not rechecked. Next: computational validation and benchmark extension. Original bibliography, protocol, main branch and earlier results unchanged.

## 2026-12-03 — Computational continuity audit and Notebook 13
- Reopened notebooks 02–12 and five actual private aggregate files; confirmed all nine means and prior model outputs. Listed 41 audit items; validation_12 folder absent. Identified erroneous grade-adjusted label for national_escs slopes: code uses ESCS alone; Notebook 11 original/rescaled slopes also unadjusted. Versioned correction and original 2018 slope 11.96483 (rounds to INE 12) recorded; no previous estimates overwritten.
- Added Notebook 13 for Level 2, national original-scale ESCS slopes/R² and quartile contrasts, fixed/recomputed cutpoint sensitivity and published reference comparisons. Verified 2018/2022 threshold sources and 2022/2025 published percentages; 2025 exact thresholds and quartile conventions remain candidate, variance not final. Notebook unexecuted; synthetic tests embedded, no new microdata results. Original protocol and main unchanged. Next run Notebook 12 and 13 and inspect aggregate outputs.

## 2026-12-03 — Notebook 12/13 execution reviewed; H1 sensitivity extension
- Read private aggregate outputs for both timestamped runs. 12/12 hashes, 3/3 structural passes, 9/9 means and weight sums; 2025 raw student compression unsupported by Python, 5/6 full CRC tests. 2018 all three mean SEs agree at published precision. Notebook13 72 estimates, 19/24 comparison rows within rounding; all nine Level2; 2018 math and 2025 science quartile and 2025 R² discrepancies preserved. No official fresh archive identity, 2025 exact threshold, complete variance or linking validation.
- Actual frequency audit resolves Zhang's 143-count arithmetic with 143 system-missing ST022Q01TA, not verified author code. Separate questionnaire/cognitive language. Added Notebook14 for common-sample ESCS grade/school sensitivity and optional 7-Zip archive metadata recovery; not run here. No new regressions or protocol edits. Prior snapshots and main preserved.

## 2026-12-03 — Notebook 14 run reviewed; H2 sensitivity notebook
- Read all five aggregate output files (180 rows, no errors). A and A-common identical. Original-scale science gradients A 11.965/11.527/17.906; D grade+school FE .768/3.217/7.150. 2018 conditional interval includes zero; other cycles candidate positive. 2018 D close to Bijou .785 but not exact replication. No causal attenuation interpretation, no cross-cycle significance; exact variance remains pending.
- Added Notebook15: conservative Arabic cognitive+questionnaire restricted code2−code1 comparison, common sample, ESCS/grade/gender/school adjustment, raw crosswalk with small-cell suppression. OECD 2018/22 definitions checked, 2025 exact national mapping unresolved. No new microdata execution, protocol or bibliography changes; optional 2025 archive check not observed. Next run Notebook15 and inspect diagnostics; verify national coding and remaining G03/G04.

## 2026-12-03 — Notebook 15 run reviewed; H3 bounded extension
- 81 aggregate estimates, zero errors. Restricted Arabic cognitive/questionnaire home-code2−code1 science D 13.462/10.140/22.714; all candidate intervals positive; B reproduces Notebook10. Weighted coverage 97.48/78.26/47.73%, not same populations. 2022 crosswalk supports cognitive match in observed categories; 2025 French group no code1, national mapping unresolved. No causal or full H2 conclusion.
- Added Notebook16 for official 2018–22 rescaled ESCS and relative rank sensitivity all cycles, three conditional 2018–22 contrasts with Holm adjustment, no formal 2025 comparisons or official trend inference. Retain G03/G04/G06 limitations. No new execution, no raw data copied, protocol unchanged.

## 2026-12-03 — Notebook 16 executed; integrated empirical synthesis
- Reviewed all seven outputs: 25 gradient estimates, 3 conditional tests, 0 errors; historical ESCS merge 6814/6814, zero unmatched/unused, 83 missing. Common-scale 2018–22 D contrast +2.550 raw p .0444, Holm .1331; none of three adjusted tests reject. Rank patterns descriptive through 2025 only. H3 inconclusive.
- Visually verified OECD 2022 Technical Report revised May 2025 pp198 and226 formulas 10.9,11.11–12; implementation agrees. Other cycles and exact estimand SEs pending. 2025 database page lacks located rescaled text, not proof no resource exists.
- Added integrated empirical synthesis and gate status matrix, preserving earlier outputs/protocol and noting H1 descriptive support, H2 restricted, H3 inconclusive. No new regressions or notebook; next targeted coding/validation and manuscript drafting, not indefinite model expansion.

## 2026-12-03 — Targeted measurement verification
- Reopened saved 2025 SPSS metadata and original 2022 SAS formats. Verified 2022 Darija/Amazigh/Hassani/other codes 897–900 and 2025 released Arabic/Moroccan Arabic/Tamazight/other labels; 687 labelled Judeo-Yemeni Arabic, national semantics unresolved. ST022Q01TA binary labels verified for both; 2018 catalog not decoded. Verified 2022 school sector/location format and 2025 school metadata/master questionnaire; actual support and 2018 exact recodes pending. No rare counts copied.
- 2018 NCES guide corroborates 80 Fay .5 and ten PVs; 2025 official science threshold rounded410, exact cutoff/variance pending. PDF screenshots and official national questionnaire/codebook/recoding archive retrieval failed. Registered M01–16, official acquisition links and bounded final robustness decisions. No new regression, protocol change or final release; next acquire national questionnaires and prepare manuscript with remaining targeted validation.

## 2026-12-03 — Manuscript drafting pass I
- Created manuscript/draft_v0.1 with modular LaTeX sections 1–3, separate bibliography and citation audit. Approximate section word counts 657/1240/539. 37 unique bibliography keys including 17 additions, 28 distinct cited keys, all resolved statically. Abou Haidar 2012 issue / 2023 online corrected in copy only. Rechecked selected theory metadata and Zhang publisher HTML; Bijou DOI re-open unavailable, prior extracted text used. No final abstract, empirical tables or causal conclusions; no TeX compilation. Original main, bibliography, protocol and main branch unchanged. Next draft historical and diplomacy sections with primary-source citations.

## 2026-12-03 — Manuscript drafting pass II: historical background
- Added Section 4 (approx. 1914 words) on colonial differentiation, independence, cooperation, Arabization, multilateral finance, domestic reform and 2026 legislation. Reopened historical source notes and document inventory; linked 14 claim groups to evidence IDs and article/page locators. Added 19 bibliography entries (56 total); 50 cited keys resolve statically. Corrected Charter link in draft copy only. No new original-document access or page checks, no TeX compilation, no new empirical inference. 1984 treaty and other archival limitations retained. Original protocol, literature bibliography and main branch unchanged. Next Section 5, bounded diplomatic financing case.

## 2026-12-03 — Manuscript drafting pass III: diplomacy and public policy
- Added Section 5 (approx. 1323 words including financing table) from previously reviewed BIOF, ASTRE and Education 2026 evidence. Table T02 separates original/amended allocations, EUR134.7m combined commitment and reported EUR1m discrepancy; no audited disbursement or specific language-linked tranche condition inferred. Added 8 bibliography entries (64 total); 58 cited keys resolve statically. Added 12 traceable diplomatic claim groups and corrected five historical map labels against original claim register. No new source retrieval, statistics or compilation. Original protocol, literature bibliography and main branch unchanged. Next data and methods draft.

## 2026-12-03 — Manuscript drafting pass IV: data and statistical methods
- Added Section 6 with T03 sample table, PV/BRR-Fay equations, H1/H2/H3 specifications, school-grade exploratory contrasts, relative rank and response reweighting. Reopened executed-code specifications and validation records; 14 traceability groups. Explicit candidate variance and outstanding coding/benchmark/sector checks. 5 documentation entries (69 total), 64 cited keys resolve statically. No new model execution, source retrieval or TeX compilation; original protocol, prior results and main branch unchanged. Next Section 7 provisional results.

## 2026-12-03 — Manuscript drafting pass V: provisional empirical results
- Added Section 7 and working T04–T08: national benchmarks, H1 specification sensitivity, restricted H2, conditional H3 and exploratory assessment-language contrasts. Reopened repository saved-output reviews and earlier preliminary register; no new computation or raw output export. H1 provisional descriptive support; H2 restricted; H3 inconclusive after Holm. Ten traceability groups; F03/F04 deferred to final display pass, T08 included provisionally in main. 69 bibliography entries, 64 cited keys and all LaTeX reference labels resolve statically. No compilation or final gate clearance; protocol, previous outputs and main branch unchanged. Next discussion, limitations/conclusion, then targeted final validation and revision.

## 2026-12-03 — Manuscript drafting pass VI: discussion and policy implications
- Added Section 8 (approx. 920 words) and eight discussion claim/implication traceability groups. Reopened proposition assessment, mechanism matrix, empirical synthesis and Section 7; distinguished P1/P2 from H1–H3 and qualified historical interpretation, socioeconomic sorting, language measures and population coverage. Three policy priorities (joint access/learning monitoring, direct language/implementation evaluation, transparent financing governance) are proposals, not causal remedies. No new data or references; 64 cited keys and cross-reference labels resolve statically. No compilation or gate clearance. Original protocol and results preserved. Next limitations and conclusion, provisional abstract, revision and validation.

## 2026-12-03 — Manuscript drafting pass VII: complete working text
- Added Section 9 (579 approximate words), provisional abstract (224 words), keywords and seven-stage revision/validation plan. All nine sections drafted, 10385 cumulative approximate body words including LaTeX/table material. Reopened original protocol, Sections 1–8 and validation records. 69 bibliography entries, 64 cited keys and all cross-reference labels resolve statically. No new regressions, references, compilation or gate clearance. Original protocol, previous output files and main branch preserved. Next initial LaTeX build, source audit and targeted final validation; no public release.

## 2026-12-03 — First complete manuscript PDF (R01)
- Retrieved and hash-verified eleven pinned sources; direct network access unavailable, project Drive source snapshot used for transport. Built XeLaTeX/Biber PDF, 28 pages; font fallback, xurl and emergency stretch resolve initial error/overfull boxes. One minor underfull box; no unresolved citations or Biber warnings. Rendered and inspected layout. Recorded build and PDF checksum. No substantive text, data, empirical, or protocol changes; PDF delivered in chat only. Next R02 source/citation audit; remaining validation and review required.

## 2026-12-03 — R02 citation verification pass 1
- Inventoried 64 cited keys by section; 13 targeted source attempts, ten successful at varying depth, three direct reopening failures. Corrected dates of French publication decrees 2015-746 and 2010-857, distinguishing publication from signature. Recorded full register and residual claim checks. No statistical changes or rebuild; R02 partial.

## 2026-12-03 — R02 primary-source verification pass 2
- 13 targeted reference entries, 11 accessed at differing depth, two failed. Cumulative 22/64 attempted, 20 accessed. Visually verified BO7485 provisions and both ASTRE evaluation pages; recovered MEF/AFD and 2025 OECD evidence; CAM/World Bank extracted passages corroborated, screenshots failed. 1919 and 1972 archives inaccessible. Updated selected source links/title in draft bibliography; no regression or rebuild. R02 partial.

## 2026-12-03 — R02 historical/technical verification pass 3
- Recovered 1972 UN treaty arts24/46; rechecked WB1982/1991 and OECD2022 formula pages. All three published 2022 mean SEs match saved NB12 estimates at reported precision (6/9 cumulative); updated G03 partial status, benchmark CSV and T04 note, added OECD Volume I citation. 29/65 citations attempted, 28 accessed, 1919 unresolved, 36 pending. No new regression or PDF rebuild.

## 2026-12-03 — R02 academic literature verification pass 4
- Reviewed 17 references, 14 new attempts (43/65 cumulative; 42 accessed). INE report date corrected to Dec2021, 2022 presentation distinguished; rounded science quartile gap clarified. Recovered Chafiqi chronology and Bijou Table3 extracted text; no page-image verification. Retained abstract-only limitations and noncausal interpretation. Added register v0.5 and report. No new regression or PDF build. Next bounded remaining policy-source checks.

## 2026-12-03 — R02 bounded final citation pass
- Attempted remaining22 cited entries; 65/65 cumulative, 62 with fresh evidence at varying depth, three inaccessible. Roadmap p7 visually verified; other extraction/metadata limits retained. Updated Constitution link and budget grant locator pp82–85 in draft and map. R02 attempt audit complete, not final source clearance; R03 next. No statistical change or PDF rebuild.

## 2026-12-03 — R03 measurement validation pass 1
- Verified 2018 master school questionnaire pp3–4 visually; five location categories vs later six, governance classification. Added NB17 targeted processed-code/context audit, optional catalog decode, 7-Zip and documentation acquisition. Updated measurement register and gates without clearance. Local dependencies unavailable; notebook not executed. Review saved aggregates before R04. No regressions or rebuild.

## 2026-12-03 — Notebook17 review and R04 handoff
- Reviewed all nine NB17 saved outputs, 3 cycles zero core errors, 7z passes (6/6 local archive tests cumulatively). No additional 2025 ESCS sentinel exclusions; 2018 catalogs decode failed and documentation option disabled. Context common n6572/6753/6222; marginal support adequate, joint cells sparse. Frozen post-exploration R04 plan and NB18 additive context/nonlinear/trim/public/city sensitivities; explicit Holm families. Not executed, no new estimates or clearance.

## 2026-12-03 — R04 Notebook18 review
- Reviewed six output files, 234 unique estimates, zero errors, all four Holm families complete. Recomputed stored variance/CI and Holm arithmetic; retained aggregate estimates only. Science curvature 3/3 and private2025 1/9 context contrasts reject; conditional interpretation and sparse support retained. Updated methods/results/discussion/limits and gates, no independent rerun or rebuild. Next R05 figures and table reconciliation.

## 2026-12-03 — R05 display sources and reconciliation
- Reopened saved NB12–16 and NB09–10 aggregate outputs; 142 T03–T08 values checked at printed precision, zero discrepancies. First combined commit exceeded tool-call limit; detailed comparison array not persisted. T01 source-type classification and F01–F04 native vector sources integrated with data/traceability. First figure-inclusive build and T02/supplements review pending. No new regressions.

## 2026-12-03 — R05 figure-inclusive manuscript build
- Verified 18 pinned source hashes; compiled 31-page PDF; visually reviewed four figure layouts and corrected F04 width. Final zero overfull boxes, one minor underfull warning. Saved build audit/checksum; PDF delivered in chat, not committed. Next editorial revision, supplementary and remaining traceability checks, independent specialist review.

## 2026-12-03 — Author and bibliography URL correction
- At author request, updated manuscript author to Mohamed Chelhi and removed three ChatGPT referral tracking parameters from bibliography URLs, retaining source destinations and page anchors. Rebuilt and checked PDF; no substantive research changes.

## 2026-12-03 — Author-directed substantive revision before R06
- Preserved five author priorities. Prepared NB19 conditional 2025 rank-gradient comparisons (four-test Holm family) and coverage selection/performance sensitivities; frozen after prior exploration, before execution. OECD whole-age top-quarter approach corroborated; no common 2025 ESCS scale or slope linking certification. No new regression run or PDF rebuild. H2 mechanism and contract/matrix acquisition next, followed by integration and editorial revision.

## 2026-12-03 — Parallel documentary acquisition (author priority 4)
- NB19 expected output path not found. Targeted Education2026 search recovered original French approval decree text and 2023 budget report programme amount; screenshots failed. Located third-party technical-note lead listing eleven purported indicators and transfers; quarantined as unauthenticated, no manuscript promotion. Prepared French transparency request draft; not sent. Signed agreement and matrix remain outstanding.

## 2026-12-03 — NB19 review and household mechanism audit handoff
- Reviewed all eight NB19 outputs, zero errors; 1/4 conditional rank contrasts rejects Holm (2025–2018 D). Directional coverage sensitivity substantial; top age-cohort quarter threshold relatively stable under lower-score noncoverage assumption. Preserved five aggregate CSVs, updated synthesis and gates; no official trend or identified coverage effect. NB20 Phase A candidate household resource audit prepared; no outcome regressions or PDF rebuild.

## 2026-12-03 — Notebook20 execution review and frozen Phase B
- Reviewed all six saved NB20 outputs (run 20261203T164012452608Z), 3 cycles, 68 schema/106 availability/114 sentinel rows, zero errors. Verified saved 2018/22/25 student metadata labels; 2025 missing ranges for three component indices and no audited occurrences. Code2 raw observed occupational/home-possession means higher, education means lower; differential HISEI availability particularly 2025 (68.61/76.66%); no validated group inference or elite label. Joint complete-case support pending. Prepared NB21 frozen post-exploration model ladder with NB15 baseline reproduction, common-sample selection, linear/nonlinear ESCS vs component specifications and nine planned science paired contrasts (Holm); all PVs/replicates and secondary descriptive outcomes. Notebook21 not executed or independently tested; source metadata limitations and G06/G08/G09 retained. No raw records or rare category counts exported, protocol and main unchanged. Next run NB21 and review aggregates before integration.

## 2026-12-12 — Notebook21 execution review (H2 household mechanism, Phase B)
- Reviewed all six NB21 outputs from both runs (20261203T170324836274Z, 20261203T170721624148Z); models file byte-identical, 99 rows, zero errors, 9/9 planned tests. NB15 D science reproduced exactly (13.46/10.14/22.71). Recomputed variance identity, CIs, p-values, Holm and paired consistency from saved aggregates: zero discrepancies. Conditional on grade, gender and school FE, ESCS adds +0.11/+0.12/+0.36; component replacement −0.75/−0.50/−0.60 (2018 only Holm .0147); curvature null. Component SES adjustment ≤5% of conditional contrast in every cycle; secondary domains similar. 2025 component sample 32.7% weighted coverage with differential retention; selection shift (−2.85) exceeds any adjustment. Interpretation bounded: measured household SES does not account for the residual within-school contrast; NB21 does not estimate the SES share of the raw 47.66/35.31/46.52 contrast. Three aggregate CSVs retained; review saved. No manuscript change, rebuild or microdata rerun. Next: freeze NB22 order-invariant decomposition of NB15 A→D attenuation (ESCS/components, grade, gender, school FE) and authenticate national home-language codes.

## 2026-12-12 — Notebook22 frozen: H2 attenuation decomposition
- Froze NB22 before execution (post-exploration, author priority 3). Order-invariant Gelbach decomposition of NB15 common-sample A→D attenuation of the reported code2−code1 contrast into ESCS, grade, gender and school-FE blocks; bracketing paths without grade (grade possibly downstream), without school FE (SES absorbs between-school sorting) and with NB21 components. Reproduction gates against NB15 A-common/C/D and NB21 C (tol .0006). One Holm family of nine science tests (P1 SES, grade, school contributions × 3 cycles); all else descriptive. Exact identity asserted per PV and replicate. Synthetic analytic checks and a full mock execution (zero errors, 234 rows, 9/9 tests) passed in the cloud workspace; not run on PISA data. Accounting decomposition, not mediation; no cross-cycle tests. Next: execute NB22 in Colab and review aggregates before any manuscript change; authenticate national home-language codes in parallel.

## 2026-12-12 — Notebook22 execution review (H2 attenuation decomposition)
- Reviewed all six NB22 outputs (run 20261212T225106322716Z): 234 rows, zero errors, all twelve NB15/NB21 reproduction gates passed, 9/9 planned tests. Recomputed identity (8e-13), variance, CIs, p and Holm: zero discrepancies. Science P1: attenuation 34.15/25.20/23.76 of 47.62/35.34/46.47; grade 25.74/21.73/20.39 (Holm <.001 ×3), school FE 8.91/4.05/4.26 (Holm .000/.132/.242), ESCS 0.19/0.08/0.08 (Holm 1 ×3). ESCS ≤0.61 without school FE; components ≤1.86 (≤5%). Same ordering in maths/reading and all paths. Code-1 reporters over-represented in grades 7–8 (≈25–29 pp); ESCS group gap 0.26/0.05/0.02, HISEI/HOMEPOS higher and parental education equal or lower for code 2. Interpretation bounded: no support for SES confounding of H2 contrast; grade composition is the main accounting correlate but may be downstream (repetition); residual contrast unexplained; noncausal accounting. Three aggregate CSVs and review retained. No manuscript change or rebuild. Next: NB23 grade-pathway audit (repetition, modal-grade heterogeneity) and authentication of national language codes/ST022 wording.

## 2026-12-12 — Full manuscript review (R05 + author correction)
- Read all nine sections, abstract, T01–T08 and F01–F04 at branch head; checked against NB12–22 outputs and gates. 65 cited keys resolve, 5 bibliography entries uncited; no rebuild (biber unavailable). Six major issues: H2 interpretation superseded by NB21–22; NB19/21/22 not integrated (2025 comparison statements now inaccurate); no diglossia/Darija/Amazigh frame; grade progression lacks conceptual/historical home despite being the main H2 correlate; candidate-SE and notebook/process language not submission-ready; thin integration of historical and survey halves (joint vs split is author decision). Proposed replacement text (abstract, methods, 7.2, T09, 8.2, conclusion) recorded but not applied. No .tex change. Next: author decisions on integration and paper structure; NB23 and code authentication.

## 2026-12-12 — Paper split decision and Notebook23 frozen (final H2 analysis)
- Author decision: split into Paper A (historical-institutional, Secs. 1–5, P1/P2) and Paper B (quantitative, H1–H3); rationale recorded in review M6 (integration cannot exceed interpretation under this design; reviewer audiences; length). Joint synthesis may follow separately.
- Correction: earlier NB21/22 reviews and the manuscript review called home-language mappings unauthenticated; measurement register M01/M03 already verifies released 2022/2025 labels (897 Darija, 898 Amazigh; 671 Moroccan Arabic, 705 Standard Moroccan Tamazight). Open items are 2018 labels (M06) and national wording. Corrected in place.
- Source search: CSEFRS PISA 2018 national report (FR) contains no home-language analysis; reports 49% repeaters (highest among participants) and 72–82 point repeater gaps (pp.125–126). 2018 codebook not retrievable here; NB23 reads it if placed at data/external/PISA2018_CODEBOOK.xlsx. Drafted (not sent) INE/CSEFRS request for national questionnaire wording.
- Froze NB23 with stopping rule (last H2 analysis before writing Paper B): Part A audit (repetition availability ≥.85, AGE, LANGN distribution, 2018 label rule) before outcomes; B1 grade-stratified contrasts (grade 10 primary), B2 repetition selection shift and Gelbach decompositions, B3 Darija/Amazigh/other vs Arabic with Amazigh−Darija planned. Holm family = executed planned science tests fixed by Part A rules. Synthetic checks and two mock executions (codebook present: family 8; absent: 7; zero errors) passed after fixing a read-only array bug found in mock; not run on PISA data. Next: author runs NB23 (optionally adding the 2018 codebook first); Paper A revision can proceed in parallel.

## 2026-12-12 — Notebook23 execution review; H2 analysis closed
- Reviewed seven NB23 outputs (run 20261212T232531036331Z): 189 rows, zero errors, NB15 gate passed, 9/9 planned tests, Holm applied; arithmetic and Gelbach identity recomputed, zero discrepancies. 2018 LANGN 897 Darija / 898 Amazigh verified from OECD codebook (counts match). Code-1 (Arabic) reporters repeated a grade 74.6/75.1/68.0% vs 45.4/46.8/45.1%, same mean age. Grade-10 within-school contrast 23.06/23.58/27.20 (Holm ≤.003); repetition contribution 8.69/7.53/5.78 (Holm <.001); Amazigh−Darija −1.12/−9.40/−1.29 (Holm 1/.027/1). Darija and Amazigh reporters both score above Arabic reporters. Interpretation bounded: progression accounts for most of the raw contrast, SES almost none; contrast persists among on-track students; outlying group is Arabic reporters, against a simple linguistic-distance account; response semantics plausible but untested. Stopping rule reached; H2 closed. Next: draft Paper B; Paper A revision in parallel.

## 2026-12-12 — Paper A v0.2 (historical-institutional article)
- Built manuscript/paper_A from draft_v0.1 Sections 1–5 (+8.1/8.3); draft_v0.1 preserved. New title, abstract, introduction, framework (diglossia, Amazigh), design with single evidentiary-conventions paragraph, discussion and conclusion; all PISA content removed. Added Section 4.5 Amazigh institutionalisation 2001–2019 from five newly registered sources (DOC054–058: IRCAM dahir 1-01-299 arts.2–3; Organic Law 26-16 arts.3–4, 31 checked in BO 7000 copy and CEFAN reproduction; Boukous 2005, 2007 (IRCAM rector); Domínguez & Mesa 2026 compiled coverage series). New cross-episode table: five commitments outpacing implementation capacity (Arabization of science, Charter art.114, Amazigh 2003, Law 51.17, Law 26-16). Corpus 58; F01 redrawn, F02 cleaned and extended, caption tags removed. Hedging 13→4, process phrases 9→2. Stub-citation build 16 pp, zero errors/overfull; full biber build not possible here. Open: Ferguson DOI and IRCAM dahir BO edition to verify; ministry coverage statistics by level; existing documentary gaps unchanged. Next: author review of Paper A; then Paper B draft.

## 2026-12-16 — Paper A review and v0.3
- Push still refused (403; Claude GitHub App not installed on the repository); author asked to install. Installed biber/biblatex in workspace; first full build of Paper A. Read full PDF. Fixed: Amazigh coverage misreport in v0.2 (planned 2004 ministry targets cited via Errihani 2007 had been reported as attained, sixth-grade value misread) → actual pupil series 544,820 (2011/12), 597,000 (2014/15), 650,936/40% primary (2025 ministerial statement); removed unsupported "no foreign partner" claim; softened comparison and abstract/conclusion overclaims; census daily-use figure (24.8%) added for home-language claim; Organic Law 26-16 paragraph content reduced to verified staged deadlines; citation mechanics (51.17 dated 2019, five merged double citations, Ferguson DOI verified); selection-on-outcome limitation added. Build 21 pp, zero warnings. Review file lists seven author issues (contrasting case, literature, Amazigh evidence, art.4 verification, venue, documentary gaps, competing account). Next: author decisions; push once app installed.

## 2026-12-16 — BIOF contrasting case added to Paper A
- GitHub access restored (Claude app installed); all session commits pushed. Author supplied BIOF research notes; each claim checked before use. Verified: Le Matin 26 Sep 2018 interview (Chafiqi): public establishments 6→58→205→302→673 (2013–14 to 2017–18), public lycée students 408→57,769, private 41,489, collège 80,941; humanities plan abandoned for lack of French-capable teachers; initial selection on French strengths; expansion under pressure from elected officials, parents, MPs; 2018–19 target 100% of lycées. Lahlou (2019, RREF 9/10 pp.144–161; dated 2017–18 in notes, corrected): French 50% of admission average, volunteer teachers from Arabic-medium bac, no training reported, code-switching for transition/materials/insecurity; sample size not reported. Médias24 2014: prior selection of candidates. Not verified (excluded): MEN activity report 2017–2021 p.33 figures (site unreachable), Chakib et al. 2024 chapter, El Bouhali & El Alaoui 2023, the 4,673 figure attributed to Chakrani et al. 2025. Added §6.4 BIOF contrasting case ("selective scaling": provision expanded by selecting pupils and teachers, not by prior capacity) and abstract sentence; corpus 61 (DOC059–061). Next: test whether selection reproduced advantage; obtain MEN report and admission data.

## 2026-12-16 — Paper A §6.4 refined (sector access) and BIOF data request drafted
- Applied author-reviewer points: "pilot-based" not "staged"; selection reduces the immediate capacity burden without creating capacity; private-sector access stated as sector-level over-representation. Verified denominators in the ministry's Recueil statistique 2023-2024 (table 5): 2017-18 upper-secondary 917,492 public, 96,739 private (reviewer notes gave 919,472 / 90,166, corrected). Recomputed: BIOF participation ≈42.9% private vs 6.3% public (≈6.8×); private 9.5% of enrolment, 41.8% of BIOF. Labelled as author's calculation across two publications. Not verified, excluded pending documents: Conseil de la concurrence income-quintile figures; MEN Bilan 2017-2021 Vol.1 p.33 (site unreachable from workspace). Drafted (not sent) MEN request for aggregate BIOF data (offer, admission, profile, teachers). Build 22 pp, zero warnings.

## 2026-12-16 — Competition Council evidence added; MEN request strengthened
- Verified Conseil de la concurrence Avis A/1/21 (1 July 2021), s.3.1 p.47 (reviewer notes said p.46): nearly half of private pupils in top income quintile vs 15.2% public; 3.1% vs 17.4% bottom quintile; INE-CSEFRS household survey 2017–18, 3,000 households. Added to §6.4 as sector-wide context, not BIOF composition (DOC062; corpus 62). MEN Bilan 2017–2021 Vol.1 still unreachable from workspace (third attempt); its p.33 figures remain excluded until the PDF is inspected. MEN request item 2 expanded (eligible, applicants, admitted, enrolled; thresholds and weights; aggregated marks for admitted and non-admitted).

## 2026-12-16 — Reviewer replacement §6.4: partial integration
- Checked reviewer's proposed §6.4 rewrite. Applied: limitations sentence (sector-wide SES figures, indicative participation rates, no individual data); "indicative and sensitive to the enrolment series" qualifier; MEN request asks for sector/academy denominators and definitions. Not applied pending documents: MEN Bilan 2017–2021 Vol.1 p.33 DNL figures (enssup.gov.ma refuses automated access, fourth attempt, including the direct PDF URL); Competition Council 90,166 private upper-secondary 2017–18 (in Graphique 16, p.48, chart not machine-readable). Page for quintile figures confirmed as 47 from page footer (reviewer: 46). 89.52% international-track pass rate deliberately excluded, as reviewer advised.

## 2026-12-16 — MEN Bilan 2017–2021 verified in browser; BIOF massification phase added
- Opened MEN Bilan d'activité 2017–2021 Vol.1 in the built-in browser (web fetcher blocked by robots.txt); PDF p.36/66 inspected visually. DNL French reinforcement 3,831 (2018–19), 10,508 (2019–20) confirmed (English reinforcement 298 / 1,991). New: international lycée tracks (Fr, Eng, Spa from 2018–19; both sectors) 54,647 / 99,651 / 131,730 / 314,253 / 467,002 pupils (2016–17 to 2020–21), 1,870 lycées in 2020–21; collège 1,119,787 pupils, 3,690 collèges (2020–21). 2017–18 total 99,651 vs Le Matin BIOF 99,258 (difference 393 ≈ English sections): corroborates interview counts. Against Recueil totals, international tracks ≈9.8% of lycée pupils 2017–18 → ≈40.0% 2020–21. Added to §6.4: selective phase followed by massification from 2019 (coincident with Law 51.17), selection no longer substitutes for capacity; case rejoins general pattern. Competition Council 90,166 (Graphique 16, p.48) could not be rendered in browser; included in a footnote as read by the author. 89.52% pass rate excluded. Corpus 63.

## 2026-12-16 — Paper A v0.4 after external review

- External review of v0.3 relayed by author; each point verified against source (see `manuscript/paper_A/REVIEW_v0.3_external_2026-12-16.md`).
- Corrected: abstract attributed all-options international-track growth (467,002 in 2020–21) to BIOF; Sec. 6.3 claimed a capacity gap "in each" episode — capacity cause is documented only for Arabization and Amazigh 2003; wrong "2026" Amazigh deadline (BO 26 Sept 2019 → 10-yr deadline 2029); corpus wording; stale BIOF limitations.
- Added: Amazigh episodes flagged as one trajectory; implementation gap vs capacity-attributed gap distinguished in 3.4/6.3/table; Grandguillaume (1983) as competing political explanation (general thesis only, page reading pending); intro bridge between historical and cooperation strands; conclusion reframed on three dimensions of negotiated continuity.
- Abstract 227 words. texcount sum ≈8,300 (v0.3 was 7,628; my earlier 6,500 figure was stale). Build: 24 pp, 0 warnings.
- Open: obtain Grandguillaume/Ennaji/Errihani; verify target-journal word limits; journal choice (reviewer suggests Current Issues in Language Planning).

## 2026-12-16 — Paper A v0.4.1 and literature phase plan

- Second-assistant follow-up on v0.4. Two edits applied: 6.3 distributional statement recast explicitly as a hypothesis; abstract BIOF wording separates linguistic competence from preparation for French-medium teaching (avoided "many without training", which would generalise from Lahlou's one-city study).
- Literature: Errihani 2023 (Springer, Language Policy vol. 35) verified to exist; Ennaji 2005 chapter order verified; page ranges for Grandguillaume, Errihani 2023 and Ennaji are relayed and unverified. LITERATURE_TARGETS.md updated. Agreed: do not submit before a v0.5 literature-integration pass.

## 2026-12-16 — v0.5 working agreement

- Baseline v0.4.1. Architecture preserved; targeted literature additions only.
- Reading order: Grandguillaume 1983 + Errihani 2023; Errihani 2006, 2008; Ennaji 2005.
- One evidence matrix per source (argument, evidence, limitations, verified pages, relevance) in `manuscript/paper_A/literature/`.
- Rules: no invented page references; no abstract-based claims where the full argument is needed; no generalisation from geographically limited studies.

## 2026-12-23 — Paper A v0.5: first literature integration

- Six uploads read in full or by chapter; evidence matrices in `manuscript/paper_A/literature/`. Grandguillaume upload was Allouche's 1989 review again; book still missing, citation stays at "general thesis".
- Errihani 2023: page offset changes inside the book (PDF−16 to ch. 5, PDF−13 in ch. 8); all page numbers taken from printed headers.
- Integrated (targeted, no restructuring):
  - 4.5: Amazigh target dated/scoped differently across sources (bac by 2008, Boukous 2005; primary by 2008–09 grade 1, ministry table in Errihani 2006 p.146; primary+secondary by 2011, Errihani 2023 pp.52, 115); launch 317 vs 354 schools (El Aissati 2011 p.216). Independent capacity evidence: 2 weeks / 3 days training (Errihani 2006 p.149); 132-teacher survey (El Aissati 2011 pp.219–222); 15% coverage 2009–10 vs plan (pp.216, 224). Non-capacity causes reported (Errihani 2023 p.115).
  - 6.3 + table: political explanations added for Arabization (p.16), Charter art. 114 (pp.54–56), Amazigh (p.115) and officialisation (p.123); capacity and political explanations often coexist within one episode. Charter row now "cause contested".
  - 2.3: one sentence on Errihani's language-stratification argument. Limitations updated.
- Not used: Errihani 2008 survey (531 university students, not population-representative); Loutfi & Noamane 2020 (position paper). Errihani 2023 survey (180 students) not comparable with 2008.
- Paper B lead: Errihani 2023 pp.59–60 reproduces INE-CSEFRS ENME 2018 first household language (Darija 79.1%, Tashelhit 11.4%, Tamazight 4.2%, Tarifit 3.0%, Hassania 1.3%, French 0.9%, Arabic 0.1%). Obtain the original as an external benchmark for PISA ST022/LANGN shares.
- Build: 25 pp, 0 warnings; texcount ≈8,600.

## 2026-12-23 — Paper A v0.5.1: review corrections

- Second-assistant review of v0.5 verified point by point.
- El Aissati 2011 p.221: corrected misreading (59% of grade-2 teachers used grade-2 materials; 32% grade-1; 9% both → "41% using first-grade materials wholly or in part"); Tifinagh literacy now marked as self-assessed.
- Organic Law 26-16 checked against BO 7000 French edition (pp. 1021, 1023; art. 35 p. 1024): art. 4 para 2 (progressive teaching at every level) = 5 years; para 3 (generalisation in lower/upper secondary) = 10 years. The 5-year deadline is not a full-coverage obligation → 26-16 reclassified "incomplete coverage, compliance not established". Episodes now: 3 documented shortfalls; 1 incomplete coverage; 1 pre-implementation only. Footnote: press (Le Matin) dates deadlines from 2021 (2026/2031). Limitation on secondary reproductions removed.
- BIOF: "concentrated" → "strongly over-represented" (≈42% of enrolment); "without creating capacity" → capacity creation unmeasured (2018–20 DNL reinforcement = investment, not sufficiency; note it post-dates the 2013–18 selective phase); "selection can no longer carry the burden" → persistence of selection unknown.
- Grandguillaume: now cited from ch. II (pp. 29–44) via author's web reproduction (no pagination; book not accessed). Read directly: legitimacy for the monarchy in Morocco; slowing/sabotage; dominant strata concede Arabization knowing their children escape it. 6.3 wording keeps "politically shaped, not single-actor design".
- Nissabouri 2005 (OpenEdition, paras): added as explicit precedent (intro, 6.1), corroboration of 1957 failure and 1966 Benhima review (4.3), and reproduction point (6.2).
- Theory: political vs institutional continuity (Errihani 2023 pp. 62–64) in 6.1; agency ≠ non-reproduction in 6.2.
- Abstract 245 words; texcount ≈9,060; 25 pp; 0 warnings. Journal requirements still to confirm.

## 2026-12-23 — Paper A v0.5.1 frozen; journal condensation checks

- Tag `paperA-v0.5.1` marks the comprehensive research version.
- Proposed v0.6 budget (relayed review): main text 6,300 words, total about 8,800-9,000. texcount on v0.5.1: 9,059 including abstract (about 8,770 in the numbered sections), so section targets must be measured on one basis.
- Current Issues in Language Planning: Instructions for Authors NOT read (site refuses automated fetching). A 9,000-word inclusive limit was seen only on a third-party site; unverified here.
- Taylor & Francis AI policy (publisher page, stored copy): disclosure of any generative AI use (tool, version, how, why); no AI authorship; no text generation without rigorous revision; some journals allow language improvement only. CILP's own rule unverified.
- AI drafted substantial parts of the manuscript. An author-written v0.6 does not remove the need to disclose this.

## 2026-12-23 — Taylor & Francis AI policy text supplied by the author

- Publisher-wide page, not the CILP Instructions for Authors (still unread).
- Content must be "created by the author". Supported uses listed: ideas, copyediting/language/translation, literature classification, coding assistance. Drafting is not listed.
- Disclosure: tool, version, how and why. Author should also check the tool's terms (IP, confidentiality, security).
- Consequence: v0.6 prose is to be written by the author; earlier AI drafting is still disclosed.

## 2026-12-23 — Paper A v0.6 cut map

- `manuscript/paper_A/CUT_MAP_v0.6.md`: author writes v0.6; main-text target 6,150 (texcount), figures and two tables to supplement. Total about 8,860 is an estimate; journal limit unverified.
- Found: conclusion overstates the five-episode result relative to 6.3; Le Matin footnote lacks a citation. Both listed for the rewrite.

## 2026-12-23 — AI comparison draft of Section 4.1 (v0.6)

- At the author's request, Claude drafted 4.1 in chat for comparison with the author's version.
- If any of that wording enters v0.6, the AI-use declaration must reflect it.

## 2026-12-23 — Paper A v0.6: author drafts of Sections 4 and 5

- `v0.6/section4.md` saved (1,749 words with headings, by wc).
- `v0.6/section5.md` saved as pasted, before fixes (696 words; target 800).
- Review of Section 5 found errors; four came from Claude's worksheet wording (BIOF "teachers", "ASTRE agreement", target scope, unnamed Moroccan ministry). Worksheet corrected.
- Légifrance BIOF text could not be reopened today; that point rests on the 3 December source notes.
- Next: author's corrected Section 5, then Section 6.

## 2026-12-23 — Paper A v0.6: Section 6 draft reviewed

Saved unchanged as `manuscript/paper_A/v0.6/section6_ai_assisted_draft.md` (1,217 words excluding table and footnote; ceiling 1,400). Not yet an accepted author draft. Open points: restore the table's evidence column; correct the Charter and Law 51.17 rows; narrow the 6.1 gateway and precedent claims; limit the 6.4 mechanism to the selective phase; complete the Errihani attribution; correct the 2021 ministry author name.

## 2026-12-23 — Paper A v0.6: Section 6, second version

Updated `v0.6/section6_ai_assisted_draft.md`. Remaining: table benchmarks and Article 114 wording; uncited calculated shares; Sénat (2016) scope — the delegation visited lycée Moulay Youssef, but the teacher and textbook difficulties are attributed to the new track, not shown to be specific to that school (checked on senat.fr).

## 2026-12-23 — Paper A v0.6: Section 6 review closed

Third version saved (`v0.6/section6_ai_assisted_draft.md`, 1,221 words excluding table, note and footnote). Three minor wording points left with the author. Shares checked against Recueil 2023-2024, table 5 (Médias24-hosted copy): 99,651 / 1,014,231 = 9.8% (2017-18); 467,002 / 1,168,360 = 40.0% (2020-21). Next: Section 7 notes.

## 2026-12-23 — Paper A v0.6: Section 7 draft reviewed

Saved unchanged as `manuscript/paper_A/v0.6/section7_draft.md`. Open points: separate the documentary method from the literature review; name colonial inheritance in the conclusion; remove the repeated cooperation sentence; say what the three dimensions belong to.

## 2026-12-23 — Paper A v0.6: Section 7 review closed

Updated `v0.6/section7_draft.md`; review points resolved. Remaining: Sections 1-3, abstract, table and supplement, references, declarations, final check.

## 2026-12-23 — Paper A v0.6: cross-section check

Relayed review checked. Applied the final 7.1 wording. Named the draft decree in 4.6 after rechecking BO 7351 (opinion 16/2023, tied to Framework Law 51.17). Still open: two or three Section 5 fixes (pilot extension, 4.4 cross-reference, why the 5.3 dates matter) and three Section 6 wording points. Branch not merged into main.

## 2026-12-23 — Paper A v0.6: approved wording edits applied

At the author's request, applied two Section 5 fixes (pilot extension; 4.4 cross-reference) and three Section 6 wording edits. Open for the author: in 5.3, say why the Charter and Roadmap dates matter.

## 2026-12-23 — Paper A v0.6: first whole-draft check

All sections and the abstract drafted. Open: 4.4 implies Arabic became official in 2011; abstract omits retention; CSEFRS abbreviated before it is defined; stray period in 4.5; repeated wording in 4.6, 5.3 and 6.4. Added the missing Section 4 heading. References not yet checked against the bibliography entry by entry.

## 2026-12-23 — Paper A v0.6: author's consistency patch applied

Applied the author's patch (CSEFRS expansion order, 2011 officialisation wording, 4.5 punctuation, 4.6 and 5.3 trims, repetition removed from 6.4). Result matches the revised full draft. Open: "retained" in the abstract; the year of the 4.6 consultations; reference check.

## 2026-12-23 — Paper A v0.6: reference list

Added "retained" (abstract) and "2023" (4.6 draft decree). Built v0.6/references_apa.md from references.bib metadata and appended it to the full draft. Metadata not re-checked against sources. Open: Recueil issuing body and original; group-author forms; Abou Haidar year; organic law URL missing.

## 2026-12-23 — Paper A v0.6: author's checked version saved

Changes: Abou Haidar dated 2012; full group-author names; HCP 2020 and 2022 yearbooks added for national enrolment totals; organic law URL; transliterated Arabic titles. NOT verified by Claude: HCP figures and pages (site did not load), organic law URL (robots.txt unreachable), Arabic titles.

## 2026-12-23 — Paper A v0.6: external verification report relayed by author

A report from another assistant (links tagged chatgpt.com) says HCP figures match. Claude: recomputed the four shares (match); the 2017-18 denominators sum to the Recueil total used earlier (1,014,231). Council report cover title matches the transliteration. Still unopened by Claude: HCP pages, organic law gazette, Abou Haidar journal page.

## 2026-12-23 — Paper A v0.6: reference checks

Confirmed by web retrieval: Grandguillaume ch. II title and pages; 2023 Council report Arabic title. Arithmetic re-run on the four reported shares: consistent. Relayed, not verified by Claude: HCP figures, organic law URL, Abou Haidar issue dating. HCP attributes its education figures to the ministry, so it is corroboration by republication, not an independent source.

## 2026-12-23 — Paper A v0.6: supplement built

manuscript/paper_A/supplement: framework figure, timeline, corpus summary, financing table, 63-entry inventory. Framework label changed from commitment-capacity gap to commitment-implementation gap. Open: framework figure omits the five-way distinction in 2.4; timeline omits 1956 and 2011; financing table and timeline not cited in text.

## 2026-12-23 — Paper A v0.6: declarations

Author states no funding and no competing interests. Saved funding, disclosure and data availability statements. AI statement pending from the author.

## Entry template
Date | decision or activity | rationale | sources / commit | limitations | next action.
