# Final consistency check

## Delivered revision

- Local source directory: `source_latest`
- Compiled PDF: `sok_en_v9_latest.pdf`
- Anonymous supplementary URL: `https://anonymous.4open.science/r/sok-llm-serving-artifacts-C58F/`
- Canonical coding source: `p1_1_master_coded_taxonomy.csv`, 210 unique records
- Generated bridge: `p1_1_security_evidence_subset.csv`, 85 rows from the same canonical source
- Appendix A includes the 85-row bridge and the complete 210-row matrix.

## Applied changes

- Restored the manuscript to single-author multi-pass coding.
- Removed all second-coder, inter-rater, Cohen's kappa, agreement, adjudication, and comparison content from the manuscript and final source package.
- Restored the single-author limitation stating that no independent double coding or inter-rater reliability statistic is claimed.
- Kept the 210/85 canonical data relationship, field definitions, r64 explanation, Table XXVI statistical labeling, Pang ROC audit, and conditional MoEcho prior-sensitivity analysis. Moved r27 (SparSEEty) to the horizon-signal set because its NDSS 2027 acceptance was not publicly verifiable at cutoff.
- Kept the anonymous supplementary URL and removed claims that supplementary materials contain second-coder files.

## Checks run

- `python source_latest/check_records.py` — PASS
- `python source_latest/citation_audit.py` — PASS
- `python source_latest/reviewer_issue_audit.py` — PASS for the remaining P1/P2 assertions, including the 210/85 P1-1 boundary
- `python source_latest/secondary_calibration.py` — PASS
- Tectonic compilation — PASS
- PDF text and visual checks — no second-coder text, no unresolved `??`, no table clipping or character overlap in the inspected appendix pages.

## Remaining limitations

- Matched prior-only predictions for the same 2,000 MoEcho traces are unavailable, so the manuscript reports conditional prior-sensitivity bounds rather than a matched empirical `m0`.
- The local publication-sync directory is clean and contains no second-coder files. The GitHub `main` branch was updated with the single-author cleanup commits.

