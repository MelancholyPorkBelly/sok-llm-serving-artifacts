# SoK LLM Serving Supplementary Materials

This repository contains the latest supplementary materials for **SoK: Side-Channel Attacks and Defenses in Multi-Tenant LLM Serving**.

## Contents

- `p1_1_master_coded_taxonomy.csv` is the canonical 211-record coding matrix.
- `p1_1_security_evidence_subset.csv` is the 86-record security-evidence bridge generated from the canonical matrix.
- `p1_1_second_coder_211.csv` and `second_coder_evidence_notes_211.csv` are the locked independent 211-row second-coder submission and evidence notes.
- `second_coder_agreement_211.csv` and `second_coder_comparison_report_211.md` report normalized pre-adjudication agreement.
- `second_coder_adjudication_log_211.csv` records every substantive field disagreement. Canonical values are retained until cited full-text evidence is reviewed.
- The original 86-row bridge pass remains available in `p1_1_second_coder_86.csv`, `second_coder_agreement.csv`, and the accompanying logs.
- `corpus.csv`, `observations.csv`, `defense_evidence.csv`, `p1_1_acceptance_ledger.csv`, and `p1_1_topic_tags.csv` contain supporting corpus metadata.
- `secondary_calibration.py` and `secondary_calibration_results.json` contain the MoEcho and Pang secondary calculations.
- `generate_appendices.py`, `check_records.py`, `citation_audit.py`, and `reviewer_issue_audit.py` provide regeneration and consistency checks.
- `sok_en_v9_latest.pdf` and `sok_en_v9_latest_source.zip` are the latest revised manuscript and source package.
- `final_consistency_check.md` records the final verification results.

## Reproducibility scope

The manuscript reports secondary analyses of published counts and ROC values. The MoEcho analysis uses conditional prior-sensitivity bounds because matched prior-only predictions for the same 2,000 traces are unavailable. It does not claim a paired prior-only baseline or paired confidence interval.

The 211-record corpus excludes eight non-archival horizon signals. They are discussed separately and do not change the archival denominator. The source corpus has no `r64`; `record_index` remains continuous while `source_key` preserves the original bibliography keys.

Anonymous review mirror

https://anonymous.4open.science/r/sok-llm-serving-artifacts-C58F/
