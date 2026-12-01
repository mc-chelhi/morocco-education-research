# The Political Economy of Education in Morocco

**Status:** Research design / working project (not peer reviewed)  
**Author:** Simo Chelhi  
**Initiated:** 2026-12-01

## Research agenda
Colonial legacies, political institutions, diplomacy, language policy and educational transformation in Morocco (1912–2026).

**Provisional first paper:** Language Policy, Socioeconomic Inequality, and Educational Outcomes in Morocco: A Historical-Institutional Analysis and Evidence from PISA 2018–2025.

## Research questions
- How have historical institutions and domestic political choices shaped language-in-education policy?
- How has international cooperation interacted with Moroccan reform priorities?
- How are socioeconomic status, language-related measures and school characteristics associated with science proficiency, and how do socioeconomic gradients differ across PISA cycles?

## Approach
Mixed-methods secondary research: historical process tracing, structured policy document analysis and complex-survey statistical analysis. The historical and empirical components are complementary; their juxtaposition alone cannot establish a causal link.

## Repository
| Path | Purpose |
| --- | --- |
| protocol/ | Research design and analysis plan |
| literature/ | Bibliography and literature review |
| policy/ | Document inventory, timeline and coding |
| data/ | Acquisition records and variable dictionary |
| analysis/ | Reproducible Python and R scripts/notebooks |
| outputs/ | Generated figures, tables and models |
| manuscript/ | LaTeX working paper |
| RESEARCH_LOG.md | Dated methodological decisions |

## Getting started
1. Review the protocol and record any revisions.
2. Obtain public-use datasets directly from the OECD and retain original files locally under data/raw/.
3. Verify codebooks, country codes, sample coverage, weights and plausible values for each cycle.
4. Create a Python environment and install requirements.txt for initial data inspection. Record exact installed versions before analysis; the initial requirements are not a locked environment.
5. Run the audit script against the local student questionnaire file; then independently reproduce official benchmark estimates before modeling.

Example: `python analysis/python/audit_pisa.py /path/to/student.sav`.

## Research integrity
No fabricated or simulated findings are represented as empirical results. Distinguish exploratory from confirmatory work; report missingness, survey design, uncertainty and limitations. Do not interpret regression associations as causal effects without a defensible design. Do not commit raw microdata, credentials or restricted documents. Observe source licensing. A publication license has not been selected.

The repository is a working research environment, not a published research paper.
