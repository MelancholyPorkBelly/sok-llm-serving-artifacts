# Final consistency check

## Delivered revision

- Local source directory: `source_latest`
- Compiled PDF: `sok_en_v9_latest.pdf`
- Anonymous supplementary URL: `https://anonymous.4open.science/r/sok-llm-serving-artifacts-C58F/`
- Canonical coding source: `p1_1_master_coded_taxonomy.csv`, 210 unique records
- Generated security-evidence bridge: `p1_1_security_evidence_subset.csv`, 85 rows from the same source
- Appendix A includes the 85-row bridge and a compact role-grouped index of the 210-record corpus. The complete row-level matrix remains in the canonical CSV.

## Applied fixes in this revision

- Table XIII now reports the corrected path sequence `11`, `7`, `6`, `4`, `3`.
- Section II-A now closes the corpus construction arithmetic as `205 + 4 + 1 = 210`.
- SparSEEty remains a horizon signal and is excluded from the archival denominator. Its discussion is labeled consistently in Sections III, V, VI, Table VII, the deployment discussion, and Appendix A.
- Appendix A now explains both the excluded horizon signal and the missing `r64` source key. The continuous record index is retained for traceability.
- Pang Table XII and Appendix B use nominal i.i.d. ROC language rather than a deterministic isolation claim. A 10x variance-inflation sensitivity check reports `10.45/sqrt(10) = 3.30`, above the Bonferroni threshold `2.81`, with the stated limitation.
- Security-evidence titles use named short forms or word-boundary ellipses. The repeated full-corpus background rows are replaced in the PDF by compact role-grouped index tables, while all fields remain in CSV.
- Citation auditing now distinguishes `127` substantive-prose archival citations from `83` display-only archival citations. The one separately tracked horizon signal is excluded from both archival counts.
- Single-author multi-pass coding remains explicit. No second coder, Cohen's kappa, or inter-rater statistic was added.

## Checks run

- `python source_latest/check_records.py` — PASS
- `python source_latest/citation_audit.py` — PASS (`127` substantive prose, `83` display-only)
- `python source_latest/reviewer_issue_audit.py` — PASS
- `python source_latest/secondary_calibration.py` — PASS
- Tectonic compilation — PASS, 36 pages
- PDF text and visual checks — PASS on the revised deployment table, Appendix A bridge/index, MoEcho calculation table, and Pang ROC table

## Remaining limitations

- Matched prior-only predictions for the same 2,000 MoEcho traces remain unavailable. The manuscript therefore reports conditional prior-sensitivity bounds rather than a matched empirical `m0`.
- Pang's nominal z-scores still rely on the published i.i.d. setup. The added variance-inflation check is a sensitivity analysis, not a proof under independent samples.
