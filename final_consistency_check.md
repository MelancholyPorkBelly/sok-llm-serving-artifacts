# Final consistency check

- Archival corpus: 209 records
- Security-evidence subset: 85 records
- Primary roles: 39 attack/audit, 43 defense, 110 mechanism/performance, 11 benchmark/evaluation, 6 survey/SoK
- Core paths: 11
- Horizon signals: 10, including SparSEEty (r27) and Cachemir (r210)
- Inter-rater comparison: 209 paired archival records, 63 normalized disagreements across 39 records
- Adjudication: all 63 initial adjudications retained Coder 1 labels. No third coder or symmetric consensus is claimed.
- Robust agreement: Gwet's AC1 and PABAK are generated in `interrater_agreement_results.csv` and AC1 is shown in Table XVI.
- P1-5: evaluation protocols and Tier-4/prefill--decode models are explicitly marked unvalidated.
- Table XII: prior-only lower bounds use `q`, with conditional interpretation.
- Reference cleanup: DOI, page, terminology and non-standard page-tail cleanup completed.
- Verification: `verify.py` passed.
- PDF layout: `verify_pdf.py` passed with 30 pages, 85 bridge IDs, embedded fonts, no overlap candidates.
