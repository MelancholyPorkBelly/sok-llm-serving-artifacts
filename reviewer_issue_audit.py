from pathlib import Path
import csv, json
ROOT = Path(__file__).resolve().parent
master = list(csv.DictReader((ROOT / 'p1_1_master_coded_taxonomy.csv').open(encoding='utf-8-sig')))
subset = list(csv.DictReader((ROOT / 'p1_1_security_evidence_subset.csv').open(encoding='utf-8-sig')))
second = list(csv.DictReader((ROOT / 'p1_1_second_coder_raw_211.csv').open(encoding='utf-8-sig')))
results = list(csv.DictReader((ROOT / 'interrater_agreement_results.csv').open(encoding='utf-8-sig')))
en123 = (ROOT / 'en123.tex').read_text(encoding='utf-8')
en45 = (ROOT / 'en45.tex').read_text(encoding='utf-8')
en67 = (ROOT / 'en67.tex').read_text(encoding='utf-8')
en810 = (ROOT / 'en810.tex').read_text(encoding='utf-8')
refs = (ROOT / 'references.tex').read_text(encoding='utf-8')
full = (ROOT / 'en_full_corpus.tex').read_text(encoding='utf-8')
checks = {
    'P1-1 corpus boundary': len(master) == 210 and len(subset) == 85 and '210 archival' in en123 and 'horizon signal' in en123,
    'P1-1 path arithmetic': '7 paths (eliminates 4 cache paths' in en810 and '6 paths (eliminates MIG' in en810 and '8 paths (eliminates 4 cache paths' not in en810,
    'P1-1 dual count': '4/11' in en810 and '6/11' in en810 and '3/11' in en810 and 'A3 \\supseteq A2' in en810,
    'P1-1 horizon wording': 'two distinct privilege models' not in en45 and 'horizon signal, arXiv:2608.02995' in en67,
    'P1-1 benchmark set': r'\cite{r146,r149,r152}' in en123 and {'r146', 'r149', 'r152'} <= {r['cite_key'] for r in subset if r['role_in_sok'] == 'benchmark/evaluation'},
    'P1-2 Zhang moved': 'two emerging non-archival preprints target this surface' in en45 and 'Zhang et al. (arXiv:2412.15431)' in en45 and 'exclude it from the speculative-decoding preprint count' in en45,
    'P1-3 dual coder text': 'Two coders independently coded' in en123 and 'pre-adjudication' in en123 and 'adjudication' in en123 and 'single author without independent double coding' not in en810,
    'P1-3 agreement outputs': len(second) == 211 and len(results) == 6 and all(float(r['normalized_agreement_percent']) > 0 for r in results),
    'P1-4 A3 dominates A2': r'$A3 \supseteq A2$' in en810 and 'embedding-lookup' in en810,
    'P1-5 Guardian title mapping': r'Guardian~\cite{r161}' in en810 and r'Guardian~\cite{r160}' not in en810 and 'Guardian: Safe GPU Sharing' in refs,
    'P1-5 raw AUC': r'Raw AUC $=0.365$' in en810 and r'95\% CI for raw AUC' in en810 and r'\text{AUC}_{\text{sym}}' in en810,
    'P1-5 Pang wording': 'Nominal i.i.d. $|z_0|=8.44$ indicates either score-sign-reversed distinguishability' in en810 and 'Confirms $>8.4\\sigma$' not in en810,
    'P1-5 variance sensitivity': '10.45/\\sqrt{10}=3.30' in en810 and 'Bonferroni threshold $2.81$' in en810,
    'P1-5 variance note placement': 'variance-inflation sensitivity assumption' in en810 and 'variance-inflation sensitivity check' not in en810.split('\\section*{Appendix A')[0],
    'P1-4 compact appendix': 'Compact role-grouped index' in full and 'Compromis' not in (ROOT / 'en_master_taxonomy.tex').read_text(encoding='utf-8'),
    'P1-4 horizon list': (ROOT / 'horizon_signals.tex').exists() and 'Horizon Signals' in (ROOT / 'horizon_signals.tex').read_text(encoding='utf-8') and '\\cite{r27}' not in en123+en45+en67+en810 and '\\bibitem{r27}' not in refs,
    'P1-5 r64': 'canonical source contains no record labeled r64' in en810 and 'Record index is the continuous presentation index' in en810,
    'P2-1 SparSEEty cautious': 'acceptance was not publicly verifiable' in (ROOT / 'horizon_signals.tex').read_text(encoding='utf-8'),
    'P2-2 role boundary': 'survey/SoK' in en123 and 'empirical assumption test or attack measurement' in en123,
    'P2-3 stable HS3': 'stable PDF at' in refs,
    'P2-4 architecture figure': (ROOT / 'fig2_deployment_architecture.pdf').exists() and 'fig2_deployment_architecture.pdf' in en810,
}
for name, passed in checks.items():
    print(('PASS' if passed else 'FAIL'), name)
if not all(checks.values()):
    raise SystemExit(1)
