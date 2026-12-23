# Reproducing the paper

The December 15, 2026 cutoff yields 209 archival publications, with 126 in prose and 83 only in tables, figures or notes. All 13 horizon signals have separate unnumbered entries in Table XIV. The distribution excludes copyrighted source papers.

## Verify and rebuild

1. Run `python verify.py` in this directory with Python 3.10 or later, without optimization. The standard-library check regenerates derived files in a temporary directory, compares saved outputs, checks manuscript counts, and checks the local document links.
2. Run `tectonic -X compile sok_en_v9.tex --keep-logs --keep-intermediates`. The two figures and generated table sources are supplied. To regenerate the optional deployment diagram, run `python draw_deployment.py` with ReportLab and its bundled Vera fonts.
3. With pypdf and pdfplumber installed, run `python verify_pdf.py sok_en_v9.pdf` on the rebuilt document. To check a separately named release PDF, pass its path instead. The PDF test targets this 29-page edition. Inspect the rendered pages alongside the checks.

## Records and references

The canonical table is [p1_1_master_coded_taxonomy.csv](p1_1_master_coded_taxonomy.csv). Its 209 rows and the 85 security records printed in Tables XVIII–XXI share the same schema. Run `python generate_appendices.py` to produce the full matrix, the subset, its compatibility copy and the four printed tables. The subset contains attacks or audits, defenses and the boundary benchmarks r146, r149 and r152. A blank secondary flag means unassessed.

Use `manuscript_ref` for the current bibliography index and `cite_key` to join versions. Entries 1–26 map to r1–r26, 27–62 to r28–r63, 63–207 to r65–r209, and 208–209 to r211–r212. No source record has key r64. SparSEEty (r27) and Cachemir (r210) remain outside the numbered corpus. Historical source identifiers and the original rating files retain their original numbering. Horizon rows in the observation and defense ledgers have an empty `ref_no`.

[Corpus metadata](corpus.csv), the [acceptance ledger](p1_1_acceptance_ledger.csv) and [reference metadata](reference_metadata.csv) document publication status. The same pagination rule applies to ICLR and MLSys. Use verified volume or publisher pages when available. Otherwise keep the proceedings link and leave the page range blank. A local PDF length is separate from a volume page range. The [topic tags](p1_1_topic_tags.csv) yield 248 overlapping assignments for Table I.

## Independent ratings and secondary analyses

Coder 1 and the independent second coder rated the same records using a shared codebook. No third arbitrator or symmetric consensus is claimed. Run `python interrater_agreement.py` to join the 210 and 211 provenance rows to the 209 archival keys. The original and final security and audit groups use the same pre-adjudication labels. The later review of r173 changes group membership. There were 63 normalized disagreements across 39 records. The initial adjudication retained Coder 1's label in all 63 cases.

The [input digests](rating_inputs.json) identify the rating files, codebook and decision logs used for this edition. They ignore the UTF-8 BOM and line-ending conventions. The two rating tables and prose counts use `agreement_rows.tex`, `disagreement_rows.tex` and `agreement_summary.tex`. A constant margin is flagged and an undefined kappa is shown as NA.

Run `python secondary_calibration.py` for the quantitative summaries. Table XII contains six exact binomial intervals. Table XXII uses reconstructed MoEcho counts and four conditional scenarios, without matched prior-only predictions. Table XXIII uses ten AUCs from a published figure. The original probe order is unavailable. The checks do not rerun experiments.
