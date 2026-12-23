# Reproducing the paper

The release covers the 209 archival publications in the bibliography and nine horizon signals as of 15 December 2026. The paper is anonymous. Its data files use local library numbers as provenance identifiers. Copyrighted source PDFs and user-specific paths are excluded.

## Run the checks

From the extracted directory with Python 3.10 or newer, run `python verify.py`. Only the standard library is required. This command rebuilds all generated CSV, JSON and LaTeX tables in a temporary directory, reruns the data and citation checks, compares the numerical tables with the manuscript and checks the saved outputs for drift. It does not rerun primary experiments. A successful run ends with `PASS: data, references, ratings and numerical tables reproduced.`

To rebuild the paper, run `tectonic -X compile sok_en_v9.tex --keep-logs --keep-intermediates`. This produces `sok_en_v9.pdf`. The figure PDFs are included. The optional layout test uses pypdf and pdfplumber. Run `python verify_pdf.py sok_en_v9.pdf` on the rebuilt PDF. For the release PDF use its full filename instead. The layout test is specific to this 29-page release and supplements visual review.

## Data sources

| Input | Use |
|---|---|
| p1_1_master_coded_taxonomy.csv | Canonical 209-row matrix after adjudication and subsequent source review. |
| p1_1_topic_tags.csv | Semantic analytical domains for Table I. The 250 assignments overlap. They are distinct from the mechanism field variation_source. |
| corpus.csv, p1_1_acceptance_ledger.csv, reference_metadata.csv | Bibliographic identifiers, evidence of publication or acceptance, verified pagination and local PDF lengths. |
| first_coder_ratings.csv | Six unmodified rating fields and key from the 209-record matrix preceding the second-coder comparison. |
| p1_1_second_coder_raw_211.csv | Original second ratings. p1_1_second_coder_raw.csv is an identical compatibility copy. Historical indices and candidate venues in this file have no effect on final membership. |
| interrater_codebook.csv | All 52 field and label combinations across the paired inputs, including 40 identity mappings. |
| adjudication_log.csv, post_adjudication_changes.csv | 63 normalized disagreements across 39 papers and the subsequent review of r173. |
| observations.csv, defense_evidence.csv | Selected claims. Multiple observations per paper are possible. Horizon observations lack a numbered reference. |
| horizon_signals.tex | Nine non-archival signals. Two related signals share one printed row. |

The continuous manuscript_ref uses bibliography indices 1--207, 209 and 210 for the 209 archival rows. The stable cite_key joins to source_key in the second file. Keys r1 through r26 match the index directly. Indices 27 through 62 map to r28 through r63 and indices 63 through 210 map to r65 through r212. SparSEEty (r27) and Cachemir (r210) are horizon signals. The original key sequence contains no r64. A raw second-coder venue label does not verify acceptance.

## Regenerating outputs after an intentional data change

1. Run generate_appendices.py to export p1_1_209_coding_matrix.csv, p1_1_security_evidence_subset.csv, its compatibility copy p1_1_master_taxonomy_attack_defense.csv and the printed bridge in en_master_taxonomy.tex. The bridge contains all attacks or audits, all defenses and the three boundary benchmarks r146, r149 and r152. The A and D flags encode documented contributions. A blank is unassessed. These flags are not an exhaustive negative screen.
2. Run interrater_agreement.py for the pre-adjudication statistics, marginal counts, disagreements and agreement_rows.tex. Original group membership uses the first coder. Final membership adds r173 to the two affected subsets. Both analyses use the same independent ratings. A constant margin is flagged and expected agreement of one makes kappa undefined.
3. Run secondary_calibration.py for secondary_calibration_results.json and p1_2_calculation_summary.csv. Table XII uses six binomial intervals. Table XXI reconstructs counts from rounded percentages. Table XXII uses ten figure AUCs under a nominal independent-probe model. Neither paired prior predictions nor time-ordered probes are available.
4. Run verify.py before building the PDF. It also calls check_records.py, citation_audit.py and reviewer_issue_audit.py.

The citation audit counts each unique key in prose once. A key seen in both prose and displays belongs to the prose category. Source PDF lengths explicitly labeled in the bibliography are separate from verified proceedings pagination. Links in a title can be clicked in the PDF.

