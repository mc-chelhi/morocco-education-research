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

## Entry template
Date | decision or activity | rationale | sources / commit | limitations | next action.
