# Final consistency check

## Delivered revision

- Source directory: `source_latest`
- Compiled PDF: `sok_en_v9_latest.pdf`
- Anonymous supplementary URL: `https://anonymous.4open.science/r/sok-llm-serving-artifacts-C58F/`
- Canonical coding source: `p1_1_master_coded_taxonomy.csv`, 210 unique archival records
- Generated security-evidence bridge: `p1_1_security_evidence_subset.csv`, 85 rows from the same source
- Horizon signals: 9 separately listed non-archival signals, excluded from the archival denominator
- Appendix A includes the 85-row bridge and a compact role-grouped index of the 210-record corpus. The complete row-level matrix remains in the canonical CSV.

## Applied fixes in this revision

- Table XIII reports the corrected path sequence `11`, `7`, `6`, `4`, `3`.
- Section II-A closes the corpus construction arithmetic as `205 + 4 + 1 = 210`.
- Two coders independently coded the 210 archival records with a shared codebook. Cohen's kappa uses pre-adjudication labels after semantic label collapsing. Disagreements are logged and adjudicated, and the adjudicated labels generate the final taxonomy and aggregate counts.
- The excluded horizon signal SparSEEty is retained as `r27` in the second-coder raw file but excluded from the 210-record agreement calculation. The current pre-adjudication Counterfactual verdict kappa is `0.962`.
- Appendix A explains the excluded horizon signals and the missing `r64` source key. The continuous record index is retained for traceability.
- The citation audit now verifies 210 numbered archival citations, 9 separately tracked horizon signals, 127 substantive-prose archival citations, and 83 display-only archival citations. `r27` is not a numbered archival citation.
- Pang Table XII and Appendix B use nominal i.i.d. ROC language rather than a deterministic isolation claim. A 10x variance-inflation sensitivity check reports `10.45/sqrt(10) = 3.30`, above the Bonferroni threshold `2.81`, with the stated limitation.
- Security-evidence titles use named short forms or word-boundary ellipses. The repeated full-corpus background rows are replaced in the PDF by compact role-grouped index tables, while all fields remain in CSV.
- P1-2 remains explicitly conditional because matched prior-only predictions for the same 2,000 MoEcho traces are unavailable. No matched empirical baseline is claimed.

## Checks run

- `python source_latest/check_records.py` — PASS
- `python source_latest/interrater_agreement.py` — PASS
- `python source_latest/citation_audit.py` — PASS (`210` archival, `9` horizon, `127` substantive prose, `83` display-only)
- `python source_latest/reviewer_issue_audit.py` — PASS
- `python source_latest/secondary_calibration.py` — PASS
- Tectonic compilation — PASS, 37 pages (underfull-box warnings only)
- PDF text and visual checks — PASS on the deployment table, Table XII, Table XIII, horizon-signal table, inter-rater table, Appendix A bridge/index, and absence of `??` placeholders

## Remaining limitations

- Matched prior-only predictions for the same 2,000 MoEcho traces remain unavailable. The manuscript therefore reports conditional prior-sensitivity bounds rather than a matched empirical `m0`.
- Pang's nominal z-scores rely on the published i.i.d. setup. The added variance-inflation check is a sensitivity analysis, not a proof under independent samples.
- The three proposed open evaluation protocols remain unvalidated in an in-situ serving experiment and are stated as future work.
