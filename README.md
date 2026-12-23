# SoK LLM Serving Supplementary Materials

This repository contains the supplementary data and source materials for **SoK: Side-Channel Attacks and Defenses in Multi-Tenant LLM Serving**.

## Contents

- p1_1_master_coded_taxonomy.csv contains the complete 211-record coding matrix.
- p1_1_master_taxonomy_attack_defense.csv contains the 86-record security-evidence subset used for the detailed security synthesis.
- p1_1_acceptance_ledger.csv and p1_1_topic_tags.csv contain supporting corpus metadata.
- corpus.csv, observations.csv, and defense_evidence.csv contain corpus and observation tables used by the audit.
- secondary_calibration.py and secondary_calibration_results.json contain the secondary-count calibration.
- check_records.py performs basic row-count and required-field checks. Run python check_records.py.
- sok_en_v9_p1_revised.pdf and sok_en_v9_p1_revised_source.zip are the revised manuscript and LaTeX source package.

## Reproducibility scope

The manuscript reports secondary analyses of published primary counts and ROC values. The MoEcho analysis uses conditional prior-sensitivity bounds because matched prior-only predictions for the same 2,000 traces are unavailable. This repository does not claim a paired prior-only baseline or paired confidence interval.

The complete coding matrix and calculation tables are also reproduced in Appendices A and B of the manuscript.

## Suggested manuscript statement

> Supplementary materials are available at https://github.com/MelancholyPorkBelly/sok-llm-serving-artifacts. The repository contains the complete 211-record coding matrix, the 86-record security-evidence subset, supporting corpus metadata, the scripts used for row-count checks and secondary quantitative calibration, and the revised manuscript source. The MoEcho analysis reports conditional prior-sensitivity bounds because matched prior-only predictions for the same 2,000 traces are unavailable.
