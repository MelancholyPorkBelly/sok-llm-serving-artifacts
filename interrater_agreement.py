from __future__ import annotations
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIRST_PATH = ROOT / 'first_coder_ratings.csv'
SECOND_PATH = ROOT / 'p1_1_second_coder_raw_211.csv'
CODEBOOK_PATH = ROOT / 'interrater_codebook.csv'
RESULTS_CSV = ROOT / 'interrater_agreement_results.csv'
RESULTS_JSON = ROOT / 'interrater_agreement_results.json'
DIFF_CSV = ROOT / 'interrater_disagreements.csv'

FIELDS = {
    'Role': 'role_in_sok',
    'Scope class': 'scope_class',
    'Counterfactual verdict': 'counterfactual_verdict',
    'Attribution status': 'attribution_status',
    'Prior-baseline status': 'prior_baseline_status',
    'Observer tier': 'observer_tier',
}

def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def load_codebook(path: Path) -> dict[tuple[str, str], str]:
    with path.open(encoding='utf-8-sig', newline='') as f:
        return {(r['field'], r['raw_label']): r['normalized_label'] for r in csv.DictReader(f)}


def metrics(a, b):
    n = len(a)
    assert n == len(b) and n > 0
    ca, cb = Counter(a), Counter(b)
    eq = sum(x == y for x, y in zip(a, b))
    expected = sum(v * cb[k] for k, v in ca.items())
    denominator = n*n - expected
    return dict(matches=eq, agreement=eq/n, expected=expected/(n*n),
                kappa=(n*eq-expected)/denominator if denominator else None,
                categories_a=len(ca), categories_b=len(cb),
                constant_margin=min(len(ca), len(cb)) == 1,
                margins_a=ca, margins_b=cb)

def indexed(path, key, n):
    records = read_csv(path)
    by_key = {r[key]:r for r in records}
    assert len(records) == len(by_key) == n
    return by_key

def export(path, data):
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=data[0].keys())
        w.writeheader()
        w.writerows(data)

first = indexed(FIRST_PATH, 'cite_key', 210)
second = indexed(SECOND_PATH, 'source_key', 211)
final = indexed(ROOT/'p1_1_master_coded_taxonomy.csv', 'cite_key', 210)
assert set(first) == set(final) == set(second) - {'r27'}
codebook = load_codebook(CODEBOOK_PATH)
assert set(codebook) == {(f, r[k][f]) for f in FIELDS.values() for k in first for r in (first, second)}
def subsets(data):
    attacks = [k for k in data if data[k]['role_in_sok']=='attack/audit']
    security = [k for k in data if k in attacks or data[k]['role_in_sok']=='defense'
                or k in {'r146','r149','r152'}]
    return security, attacks
before, attacks = subsets(first)
after, revised = subsets(final)
assert set(after)-set(before)==set(revised)-set(attacks)=={'r173'}
groups = {'All': list(first), 'Original security': before, 'Original audits': attacks,
          'Final security': after, 'Final audits': revised}
assert list(map(len,groups.values())) == [210,85,38,86,39]
results, differences, flat = [], [], []
for name, keys in groups.items():
    for display, f in FIELDS.items():
        a, b = [[r[k][f] for k in keys] for r in (first,second)]
        na, nb = [[codebook[f,x] for x in col] for col in (a,b)]
        raw, norm = metrics(a,b), metrics(na,nb)
        item = dict(stratum=name, field=display, field_key=f, n=len(keys))
        results.append(dict(**item, raw=raw, normalized=norm))
        flat.append(dict(**item, **{p+'_'+k:v for p,out in [('raw',raw),('normalized',norm)]
                                    for k,v in out.items() if not k.startswith('margins')}))
        if name=='All':
            for k,x,y,nx,ny in zip(keys,a,b,na,nb):
                if nx!=ny:
                    differences.append(dict(source_key=k,field=display,field_key=f,
                        coder_1_label=x,coder_2_label=y,normalized_coder_1_label=nx,
                        normalized_coder_2_label=ny))
export(RESULTS_CSV, flat)
export(DIFF_CSV, differences)
summary=dict(archival=210, excluded=['r27'], normalized_disagreements=len(differences),
             records_with_disagreements=len({d['source_key'] for d in differences}),
             results=results)
RESULTS_JSON.write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
def pair(m):
    k = 'NA' if m['kappa'] is None else f"{m['kappa']:.3f}"
    if m['constant_margin'] and k!='NA':
        k += r'^{*}'
    return f"{100*m['agreement']:.1f}"+r'\% / $'+k+'$'
lines=[]
for i, display in enumerate(FIELDS):
    vals=[r for r in results if r['field']==display]
    if i: lines.append(r'\addlinespace[2pt]')
    for mode in ['raw','normalized']:
        title = display if mode=='raw' else ''
        lines.append(' & '.join([title, 'Raw' if mode=='raw' else 'Mapped']+
                     [pair(v[mode]) for v in vals])+r'\\')
(ROOT/'agreement_rows.tex').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('Pre-adjudication agreement: 5 strata x 6 fields x 2 scales;',len(differences),
      'differences across',summary['records_with_disagreements'],'records')
