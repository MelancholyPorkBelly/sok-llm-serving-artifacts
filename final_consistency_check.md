# Final consistency check

## Current revision

- Source directory: `source_latest`
- Compiled PDF: **36 pages**
- Anonymous review URL: `https://anonymous.4open.science/r/sok-llm-serving-artifacts-C58F/`
- Anonymous URL check: **HTTP 200**

## P1 corrections

| Check | Result |
| --- | --- |
| Personal GitHub URL absent from manuscript | **True** |
| Anonymous URL present in Supplementary Materials | **True** |
| Canonical master rows | **211** |
| Security-evidence subset rows | **86** |
| Required fields blank | **0** |
| P1-2 attribution placeholder rows | **0** |
| `r152` benchmark attribution status corrected | **True** |
| Full bridge attribution column | **True** |
| Abstract `prove` wording removed | **True** |
| Table calibration `proves systematic...` wording removed | **True** |
| `269/663` and completed-case `269/630` both reported | **True** |
| Citation split | **132 outside-map, 79 map-only** |
| Citation counting rule | **Table I footnotes count as outside-map citations** |
| Distributed prefill--decode boundary note | **True** |
| `S-LoRA` normalization | **True** |

## Data integrity

- Role counts in the 211-record canonical source are 39 attack/audit, 44 defense, 110 mechanism/performance, 11 benchmark/evaluation, and 7 survey/SoK.
- The 86-row subset contains 39 attack/audit, 44 defense, and 3 benchmark/evaluation records.
- `r64` remains absent from the source corpus. The presentation index remains continuous from 1 to 211 and the source key resumes at `r65` at index 64.
- `check_records.py` passes the row-count, schema, attribution, variation-source, and bridge-column assertions.
- `citation_audit.py` reports 211 cited keys, 132 outside-map keys, and 79 map-only keys.

## Layout check

The compact bridge tables were recompiled after adding the Attribution column. Visual inspection covered the abstract, Supplementary Materials page, bridge tables, full 211-row matrix, Table XXVI, and Table XXVII. No cross-column overlap or clipping was observed. Tectonic reports only underfull-box warnings. The compiled PDF is 36 pages.

## Remaining methodological limitations

The manuscript still has single-author coding and does not claim Cohen's kappa. That limitation is disclosed rather than replaced by an invented reliability statistic. The six non-archival preprints remain separated from the 211-record archival corpus. Matched prior-only predictions for the same 2,000 MoEcho traces remain unavailable, so the paper reports conditional prior-sensitivity bounds rather than a matched baseline.
