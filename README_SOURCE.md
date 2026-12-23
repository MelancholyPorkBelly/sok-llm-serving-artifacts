# English SoK Source (v9)

This directory contains the English LaTeX source, generated appendix tables, and reproducibility checks for the revised manuscript. The archival corpus contains 210 published or formally accepted works selected under the inclusion rule stated in Section II. Nine non-archival preprints are tracked separately as horizon signals and are excluded from the 210-record denominator.

The source compiles with:

```powershell
tectonic --outdir .. sok_en_v9.tex
```

The canonical source is `p1_1_master_coded_taxonomy.csv`, which contains 210 unique records and the required coding fields. `generate_appendices.py` deterministically generates the 85-row security-evidence subset and both appendix table families from that single source. `check_records.py` verifies row counts, required fields, schemas, role counts, P1-2 attribution corrections, and the missing `r64` source key. `citation_audit.py` recomputes 127 substantive-prose archival citations and 83 display-only archival citations. It also verifies the nine separately listed horizon signals and confirms that `r27` is not used as a numbered archival citation. `secondary_calibration.py` regenerates the MoEcho calculation summary and the ten-curve Pang ROC JSON.

Two coders independently coded the 210 archival records using a shared codebook. Cohen's kappa is computed from the pre-adjudication labels after collapsing semantically equivalent labels. Disagreements are recorded in `interrater_disagreements.csv`, resolved in `adjudication_log.csv`, and the adjudicated labels generate the final canonical taxonomy and aggregate counts. The excluded horizon signal SparSEEty is retained in the second-coder file as `r27` but is excluded from the 210-record agreement calculation. The current pre-adjudication results are Role 0.948, Scope class 0.957, Counterfactual verdict 0.962, Attribution status 0.894, Prior-baseline status 0.922, and Observer tier 0.865. These values are reported as agreement diagnostics, not as post-adjudication agreement.

Appendix A contains the 85-row security-evidence bridge followed by a compact role-grouped index of the 210-row corpus. The complete row-level matrix remains in the canonical CSV. The presentation index is continuous from 1 to 210. Source keys are preserved. The source corpus has no `r64`, so the key sequence resumes at `r65` from record index 64.

The paper reports no new primary experiments. Quantitative values are transcribed from cited primary studies. Secondary statistical calibrations are limited to published counts and ROC values. Raw MoEcho Wilson intervals are distinguished from uniform-shifted prior-sensitivity intervals. The Pang appendix transcribes all ten isolated AUC values available in Figure 3. Matched prior-only predictions for the same 2,000 MoEcho traces remain unavailable, so P1-2 reports conditional prior-sensitivity bounds and does not claim a matched empirical baseline. The three proposed open evaluation protocols remain unvalidated in an in-situ serving experiment and are stated as future work.

Supplementary materials: https://anonymous.4open.science/r/sok-llm-serving-artifacts-C58F/
