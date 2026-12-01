# Analysis

- notebooks/: exploratory notebooks with no raw microdata embedded in outputs.
- python/: acquisition, inspection, cleaning and visualization.
- R/: survey-aware statistical analysis (packages and versions to be selected after data audit).

The initial audit script inspects a local SPSS file. It is not a PISA estimation pipeline. All proficiency estimates must account for the full plausible-value set, final student weights and replicate weights using the cycle-specific technical documentation. Do not calculate standard errors as if PISA were a simple random sample.
