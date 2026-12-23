# SoK LLM Serving Supplementary Materials

This repository contains the latest anonymous supplementary materials for **SoK: Side-Channel Attacks and Defenses in Multi-Tenant LLM Serving**.

## Contents

- `p1_1_master_coded_taxonomy.csv` contains the complete 211-record canonical coding matrix.
- `p1_1_security_evidence_subset.csv` contains the 86-record security-evidence bridge.
- `p1_1_second_coder_86.csv` contains the locked independent second-coder pass for all 86 bridge rows.
- `second_coder_agreement.csv` reports pre-adjudication agreement and Cohen's kappa.
- `second_coder_adjudication_log.csv` records field-level disagreements and source-based resolutions.
- `corpus.csv`, `observations.csv`, `defense_evidence.csv`, `p1_1_acceptance_ledger.csv`, and `p1_1_topic_tags.csv` contain supporting corpus metadata.
- `secondary_calibration.py` and `secondary_calibration_results.json` contain the MoEcho and Pang secondary calculations.
- `generate_appendices.py` regenerates the 211-row matrix and 86-row bridge from the canonical source.
- `check_records.py` checks row counts, schemas, defense-boundary rendering, the second-coder file, and the missing `r64` source key.
- `citation_audit.py` recomputes the 132 outside-map and 79 map-only citation counts.
- `sok_en_v9_p1_revised.pdf` and `sok_en_v9_p1_revised_source.zip` are the latest revised manuscript and source package.
- `final_consistency_check.md` records the final verification results.

## Reproducibility scope

The manuscript reports secondary analyses of published counts and ROC values. The MoEcho analysis uses conditional prior-sensitivity bounds because matched prior-only predictions for the same 2,000 traces are unavailable. It does not claim a paired prior-only baseline or paired confidence interval.

The 211-record corpus excludes eight non-archival horizon signals. They are discussed separately and do not change the archival denominator.

Anonymous review mirror

https://anonymous.4open.science/r/sok-llm-serving-artifacts-C58F/
