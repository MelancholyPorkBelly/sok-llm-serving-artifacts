from pathlib import Path
import csv, re
ROOT=Path(__file__).resolve().parent
master=list(csv.DictReader((ROOT/'p1_1_master_coded_taxonomy.csv').open(encoding='utf-8-sig')))
subset=list(csv.DictReader((ROOT/'p1_1_security_evidence_subset.csv').open(encoding='utf-8-sig')))
en123=(ROOT/'en123.tex').read_text(encoding='utf-8')
en45=(ROOT/'en45.tex').read_text(encoding='utf-8')
en810=(ROOT/'en810.tex').read_text(encoding='utf-8')
refs=(ROOT/'references.tex').read_text(encoding='utf-8')
checks={
 'P1-1 benchmark set': r'\cite{r149,r152,r170}' in en123 and {'r149','r152','r170'} <= {r['cite_key'] for r in subset if r['role_in_sok']=='benchmark/evaluation'} and next(r for r in master if r['cite_key']=='r146')['counterfactual_verdict']=='Survives Dedicated Physical Host',
 'P1-2 Zhang moved': 'two emerging non-archival preprints target this surface' in en45 and 'Zhang et al. (arXiv:2412.15431)' in en45 and 'exclude it from the speculative-decoding preprint count' in en45,
 'P1-3 211 second coding': (ROOT/'p1_1_second_coder_211.csv').exists() and (ROOT/'second_coder_agreement_211.csv').exists() and '211-row pre-adjudication agreement' in en123 and '58 rows' in en123,
 'P1-4 A3 dominates A2': r'$A3 \supseteq A2$' in en810 and 'MoEcho' in en810 and 'embedding-lookup' in en810,
 'P1-5 Guardian title mapping': 'Guardian~\\cite{r161}' in en810 and 'Guardian~\\cite{r160}' not in en810 and 'Guardian: Safe GPU Sharing' in refs,
 'P1-5 raw AUC': r'Raw AUC $=0.365$' in en810 and r'95\% CI for raw AUC' in en810 and r'\text{AUC}_{\text{sym}}' in en810,
 'P1-5 r64': 'canonical source contains no record labeled r64' in en810 and 'Record index is the continuous presentation index' in en810,
 'P2-1 SparSEEty cautious': 'Public NDSS 2027 acceptance was not independently verifiable' in refs and 'acceptance status was not publicly verifiable' in en123,
 'P2-1 year basis': 'LNCS proceedings volume for a 2026 symposium' in en123,
 'P2-2 role boundary': 'survey/SoK' in en123 and 'empirical assumption test or attack measurement' in en123,
 'P2-3 DOI v1': '10.18653/v1/2026.emnlp-main.585' in refs,
 'P2-3 stable HS3': 'stable PDF at' in refs,
 'P2-3 Springer underscores': '978-3-319-45744-4_2' in refs and '978-3-030-25540-4_8' in refs,
 'P2-4 architecture figure': (ROOT/'fig2_deployment_architecture.pdf').exists() and 'fig2_deployment_architecture.pdf' in en810,
}
for k,v in checks.items():print(('PASS' if v else 'FAIL'),k)
if not all(checks.values()): raise SystemExit(1)
