# Final consistency check

## Current revision

- Source directory: `source_latest`
- Compiled PDF: **38 pages**, `sok_en_v9_latest.pdf`
- Anonymous review URL: `https://anonymous.4open.science/r/sok-llm-serving-artifacts-C58F/`
- GitHub supplementary repository: `https://github.com/MelancholyPorkBelly/sok-llm-serving-artifacts`
- Both URLs returned HTTP 200 during the check.

## Data and second coding

| Check | Result |
| --- | --- |
| Canonical master rows | **211** |
| Security-evidence subset rows | **86** |
| Second-coder rows | **86** |
| Second-coder independent lock | **True** |
| Second-coder viewed first-round files | **False** |
| Required canonical fields blank | **0** |
| 86-row field schema matches canonical source | **True** |
| Role counts in 86-row bridge | **39 attack/audit, 44 defense, 3 benchmark/evaluation** |
| `r64` absent and explained | **True** |
| Citation split | **132 outside-map, 79 map-only** |

Pre-adjudication Cohen's kappa is recorded in `source_latest/second_coder_agreement.csv`. Nominal single-label results are role .934, observer tier .570, scope .809, counterfactual verdict .764, attribution .680, and prior-baseline status .913. The multi-label variation source has 52.3% exact set agreement and macro binary-label kappa .667.

## Reviewer issue fixes

| Issue | Status |
| --- | --- |
| Gao et al. input/output cosine values | **Fixed**. Output is 98.0%; input is 98.7%. |
| 44 defense rows pointing generically to Table XI | **Fixed**. Each row now has a variation-derived `Defense boundary`; no blanket Table XI reference remains. |
| `r30` variation-source drift | **Fixed**. Canonical value is `state reuse/cache`. |
| `r160` role boundary | **Fixed in text**. Guardian is explicitly an intervention citation while remaining mechanism/performance in the canonical corpus. |
| `r172`/`r173` role boundary | **Explicitly documented**. `r172` is attack/audit and `r173` is survey/background. |
| Horizon-signal attack/defense imbalance | **Improved**. Added verified defense and API-cache audit preprints, excluded from 211 denominator. |
| Pang folded-AUC CI below 0.5 | **Fixed**. Table XXVII reports raw signed-AUC Hanley--McNeil intervals. |
| Küchler 269/630 CI method mix | **Fixed**. Uses exact Clopper--Pearson [38.8%, 46.7%]. |
| `r64` numbering and appendix orphan line | **Fixed**. Explanation retained and Appendix A starts on a new page. |
| Second-coder IRR | **Fixed**. Independent 86-row pass, agreement report, raw file, and disagreement log included. |

## Automated and visual checks

- `python source_latest/check_records.py` **PASS**
- `python source_latest/citation_audit.py` **PASS**
- `python source_latest/secondary_calibration.py` **PASS**
- Tectonic compilation **PASS** with underfull-box warnings only
- Visual inspection covered the Supplementary Materials page, Appendix A definitions, bridge tables, full matrix, Table XII, and Table XXVII. No character overlap or clipping was observed.

## Remaining disclosed limitations

The second coding pass covers the 86-row security-evidence bridge. The remaining 125 corpus records remain single-coded. The earliest exploratory hit-and-exclusion log is incomplete. Matched prior-only predictions for the same 2,000 MoEcho traces remain unavailable, so the manuscript reports conditional prior-sensitivity bounds rather than a matched baseline.
