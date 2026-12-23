"""Check displayed numbers against freshly calculated tables."""
import csv, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def text(f):
    return (ROOT/f).read_text(encoding='utf-8-sig')
def load(f):
    with (ROOT/f).open(encoding='utf-8-sig',newline='') as stream:
        return list(csv.DictReader(stream))
body=text('en810.tex')
intro=text('en123.tex')
refs=text('references.tex').split(r'\bibitem')
bridge=text('en_master_taxonomy.tex')
assert 'en_full_corpus' not in body and bridge.count(r'\label{tab:master-taxonomy-')==4
assert re.findall(r'^(\d+) & (r\d+) &',bridge,re.M)==[(r['manuscript_ref'],r['cite_key']) for r in load('p1_1_security_evidence_subset.csv')]
assert 'r64' not in body.split(r'\onecolumn')[0]
assert 'single author without independent' not in intro+body
assert r'Guardian~\cite{r161}' in body and 'Guardian: Safe GPU Sharing' in text('references.tex')
assert '4/11' in body and '6/11' in body and '3/11' in body and 'Evidence status' in body
assert 'prior-only' in body and 'block bootstrap' in body and 'variance-inflation sensitivity assumption' not in body
assert 'Supplementary Verification Summary' in body and 'Scope / Domain' in text('en_defenses.tex')
assert '1-d' in text('en67.tex') and 'MCP' in text('en67.tex') and 'Pang' not in intro.split(r'\end{abstract}')[0]
assert 'hs3-workshop.github.io/2026-papers/hs3-2026-smahi-llm-sc.pdf' in refs[20]
assert 'arXiv:2412.15431' in text('en45.tex') and 'acceptance status was not publicly verifiable' in intro
assert 'fig2_deployment_architecture.pdf' in body and (ROOT/'fig2_deployment_architecture.pdf').is_file()
for r in load('reference_metadata.csv'):
    i=int(r['manuscript_ref'])
    if r['pages']:
        assert r['pages'].replace('–','--') in refs[i], (i,r['pages'])
    else:
        assert 'https://' in refs[i] or 'arXiv:' in refs[i]
        if r['page_basis'].startswith('Accepted'):
            assert 'accepted for' in refs[i] and 'arXiv:' in refs[i]
    if r['doi']:
        assert r['doi'] in refs[i], (i,r['doi'])
data=json.loads(text('secondary_calibration_results.json'))
main=body.split(r'\label{tab:calibration}')[1].split(r'\end{table*}')[0]
def compact(s):
    return s.replace(' ','').replace(r'\%', '%').replace('{,}',',')
cp=[l for l in main.splitlines() if l.startswith('Exact Clopper')]
assert len(cp)==4 and len(data['Clopper_Pearson'])==6
for d in data['Clopper_Pearson']:
    line=next(l for l in cp if d['source_key']+'}' in l)
    lo,hi=d['cp95']
    assert f"{d['successes']}/{d['n']}" in line
    assert f"{100*d['rate']:.1f}%" in compact(line)
    assert f'[{100*lo:.1f}%,{100*hi:.1f}%]' in compact(line)
mo=[l for l in body.splitlines() if l.startswith(('Unstructured &','Templated &'))]
assert len(mo)==len(data['MoEcho'])==4
for line,d in zip(mo,data['MoEcho']):
    assert not d['matched_prior_only_available']
    lo,hi=d['raw_wilson_ci_m1']
    low,high=d['uniform_shifted_interval']
    for token in [d['condition'], f"{d['correct']:,}/{d['n']:,}",f"{100*d['m1']:.1f}%",
                  f'[{100*lo:.2f}%,{100*hi:.2f}%]', f'[{100*low:.2f},{100*high:.2f}]',
                  f"{100*d['conditional_m0']:.0f}%",f"{100*d['delta_m']:.1f}"]:
        assert token in compact(line),token
    example=next(l for l in main.splitlines() if d['condition'].lower()+' (' in l)
    for token in [f"{100*d['delta_m']:.1f}",f'[{100*low:.2f},{100*high:.2f}]',f"{100*(d['m1']-1/116):.2f}"]:
        assert token in compact(example),token
roc=[l for l in body.splitlines() if l.startswith('Llama-2-')]
assert len(roc)==len(data['Pang_Figure3_isolated_curves'])==10
assert data['Pang_bonferroni_significant_count']==5
for line,d in zip(roc,data['Pang_Figure3_isolated_curves']):
    cells=line.split(' & ')
    lo,hi=d['hanley_mcneil_ci95_raw_auc']
    assert cells[:6]==[d['model'],str(d['shared_tokens']),f"{d['raw_auc']:.3f}",
            f"{d['symmetric_auc']:.3f}",f'[{lo:.3f},{hi:.3f}]',f"{d['abs_z_null']:.2f}"]
    p=d['adjusted_p']
    assert (p<.05)==('not significant' not in cells[-1])
    if p<1e-15:
        assert '<10^{-15}' in cells[-1]
    elif p<1e-5:
        assert 1.35e-6<=p<1.45e-6 and r'1.4\times10^{-6}' in cells[-1]
    else:
        assert (f'{p:.4f}' if p<.01 else f'{p:.3f}') in cells[-1]
    if d['abs_z_null'] in (10.45,8.44):
        assert f'[{lo:.3f},{hi:.3f}]' in main and cells[5] in main
print('Matched bibliography links and pagination, 85 bridge IDs, 6 binomial intervals, 4 sensitivity scenarios and 10 ROC diagnostics.')

