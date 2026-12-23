# Final consistency check

## Current revision

- Source directory: `source_latest`
- Compiled PDF: `sok_en_v9_latest.pdf`, 28 pages
- Anonymous review URL: `https://anonymous.4open.science/r/sok-llm-serving-artifacts-C58F/`
- GitHub supplementary repository: `https://github.com/MelancholyPorkBelly/sok-llm-serving-artifacts`
- Previous revision archived at `previous/20261223_172502/`

## New 211-row second coding

- Completed coding rows: **211**
- Evidence-note rows: **211**
- Locked completion record: **true**
- Coding-file SHA-256 and evidence-note SHA-256 verified against the completion record
- Rows marked `needs_adjudication=yes`: **58/211**
- The second coder used independent labels. Equivalent status phrases were normalized only for agreement calculation. Canonical labels were not overwritten automatically.

| Field | Agreement used in manuscript | Cohen's kappa |
|---|---:|---:|
| Role | 88.6% | 0.825 |
| Observer tier | 52.1% | 0.260 |
| Variation source | 56.9% exact set | 0.582 binary-label macro kappa |
| Scope class | 85.3% normalized | 0.782 |
| Counterfactual verdict | 81.0% normalized | 0.721 |
| Attribution status | 89.1% normalized | 0.671 |
| Prior-baseline status | 92.4% normalized | 0.782 |

## Reviewer issue status

| Issue | Status |
|---|---|
| P1-1 benchmark set and r146/r170 synchronization | **Pass**. The bridge and正文 use `r149`, `r152`, `r170`; `r146` is an attack/audit row with `Survives Dedicated Physical Host`. |
| P1-2 Zhang preprint mechanism | **Pass**. Zhang is described under autoregressive output-token-count timing and excluded from the two speculative-decoding preprints. |
| P1-3 second coding coverage | **Addressed with limitation**. All 211 rows now have an independent second coding pass, a normalized agreement report, and a row-level disagreement log. Observer-tier agreement remains low and 58 rows remain flagged for source-based adjudication. |
| P1-4 Tier 4 privilege dominance | **Pass**. The text and Table XIV distinguish the original measured five-path count from the `A3 superset A2` residual MoEcho/Gao risk surface and list host-side controls. |
| P1-5 cross-reference, AUC, r64 and layout | **Pass**. Guardian is title-mapped to `r161`, which renders as citation [160] because the source key sequence omits r64. Raw AUC confidence intervals are separate from AUC_sym. The r64 explanation and record-index/source-key distinction remain explicit. |
| P2-1 SparSEEty and year basis | **Pass**. SparSEEty is labeled arXiv/preprint with public acceptance not independently verifiable at cutoff. The 2026 LNCS volume-year convention is stated. |
| P2-2 website-fingerprinting roles | **Pass**. The manuscript defines Survey/SoK versus empirical assumption-audit coding. |
| P2-3 reference metadata | **Pass for verified corrections**. AgentSpec now uses the `/v1/` ACL DOI. Stable HS3 PDF and Springer DOI underscores are present. Unverified DOI or acceptance claims were not fabricated. |
| P2-4 visualization | **Pass**. Fig. 2 shows the five tiers, observer locations, and RDMA/PCIe/NVLink boundary. |

## Checks run

- `python source_latest/check_records.py` — **PASS**
- `python source_latest/citation_audit.py` — **PASS**
- `python source_latest/secondary_calibration.py` — **PASS**
- `python source_latest/reviewer_issue_audit.py` — **PASS for all P1/P2 assertions**
- Tectonic compilation — **PASS**, underfull-box warnings only
- Visual inspection — pages 3, 8, 15, 16, 17, 18, 19, 27 and 28 rendered without clipping or character overlap

## Known limitation

The second-coder evidence notes frequently begin with title/abstract and keyword locators. The 211-row pass is therefore reported as pre-adjudication independent coding. The manuscript does not claim that the 58 flagged rows are finalized consensus labels.
