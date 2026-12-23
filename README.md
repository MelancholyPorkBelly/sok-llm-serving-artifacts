# SoK on side channels in multi-tenant LLM serving

[Manuscript](sok_en_v9_latest.pdf) · [Source and tables](sok_en_v9_latest_source.zip) · [Reproduction guide](README_SOURCE.md)

Run python verify.py with Python 3.10 or later. The script uses the standard library and checks derived files in a temporary directory. The optional PDF checks are described in the reproduction guide.

| Material | Contents |
|---|---|
| [Full coding matrix](p1_1_210_coding_matrix.csv) | 210 bibliographic records, including three accepted papers awaiting proceedings. |
| [Security evidence](p1_1_security_evidence_subset.csv) | 39 audits or attack papers, 44 defenses and three boundary benchmarks. |
| [Ratings](interrater_agreement_results.csv) | Raw and normalized agreement on six fields in five strata. |
| [Label dictionary](interrater_codebook.csv) | Every observed label and its normalized form for paired records. |
| [Post-adjudication review](post_adjudication_changes.csv) | Changes to one study after the initial adjudication. |
| [Secondary calibration](secondary_calibration_results.json) | Exact binomial intervals, conditional sensitivity bounds and nominal ROC diagnostics. |
| [Reference metadata](reference_metadata.csv) | Bibliography mapping, persistent links and pagination status. |

Removing the three pending papers leaves 207 publications, 83 security records and the same 11 core paths. Nine horizon signals remain outside all archival denominators. No matched prior-only predictions for the 2,000 evaluation examples were available.
