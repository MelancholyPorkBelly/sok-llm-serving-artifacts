# Reviewer issue resolution

| Reviewer item | Resolution |
| --- | --- |
| P1-1 anonymous submission | Replaced the personal GitHub URL in the manuscript with the supplied anonymous.4open.science URL. The URL returned HTTP 200 during the check. |
| P1-2 coding placeholders | Corrected `r8`, `r42`, and `r152`. Added automated assertions and an Attribution column to all security-evidence bridge tables. |
| P1-3 coding boundaries | Corrected the clear variation-source labels for CacheSolidarity, NetShaper, and Pacer. The single-author coding limitation remains disclosed. The review's `[172]/[173]` role claim was not applied because the current bibliography maps Juárez to `r173` and Shen to `r172`, with the existing roles matching those titles. |
| P1-4 statistical wording | Replaced the abstract and table use of `prove` with nominal-null wording. Added the conservative 269/663 rate and the completed-case 269/630 rate with Wilson interval. |
| P1-5 citation split | Added `citation_audit.py` and changed the manuscript to 132 outside-map and 79 map-only citations, explicitly counting Table I footnotes as outside-map citations. The intentional `r64` source-key gap remains explained. |
| P2-1 preprint boundary | Added a sentence to the abstract stating that six non-archival preprints are tracked separately and excluded from the 211-record archival count. |
| P2-2 appendix readability | Added a compact Attribution column and compact status labels to the 86-row bridge, then recompiled and visually checked the tables. |
| P2-3 references | Normalized `S-LoRA` in the bibliography and data tables. |
| P2-4 disaggregated serving | Added an explicit note about KV transfer, RDMA/PCIe/shared-fabric observation boundaries and A2/A3/A4 observers. |

The arithmetic checks for Clopper--Pearson, Wilson, Pang ROC, and MoEcho remain unchanged and pass. The manuscript does not claim a matched prior-only baseline or an independent inter-rater reliability statistic.
