from __future__ import annotations
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIRST_PATH = ROOT / 'p1_1_master_coded_taxonomy.csv'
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

def normalize(field: str, value: str, codebook: dict[tuple[str, str], str]) -> str:
    return codebook.get((field, value), value)

def cohens_kappa(a: list[str], b: list[str]) -> tuple[float, float]:
    if len(a) != len(b) or not a:
        raise ValueError('ratings must have the same non-zero length')
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    counts_a = Counter(a)
    counts_b = Counter(b)
    pe = sum((counts_a[label] / n) * (counts_b[label] / n)
             for label in set(counts_a) | set(counts_b))
    kappa = (po - pe) / (1 - pe) if pe != 1 else 1.0
    return po, kappa

first = {r['cite_key']: r for r in read_csv(FIRST_PATH)}
second = {r['source_key']: r for r in read_csv(SECOND_PATH)}
codebook = load_codebook(CODEBOOK_PATH)
if 'r27' not in second:
    raise AssertionError('second coder file must contain r27 for explicit exclusion')
second_for_kappa = {k: v for k, v in second.items() if k != 'r27'}
keys = sorted(set(first) & set(second_for_kappa), key=lambda key: int(key[1:]))
if len(first) != 210 or len(second) != 211 or len(keys) != 210:
    raise AssertionError(f'expected first=210, second=211, common=210, got {len(first)}, {len(second)}, {len(keys)}')

results = []
disagreements = []
for display_name, field in FIELDS.items():
    raw_a = [first[key][field] for key in keys]
    raw_b = [second_for_kappa[key][field] for key in keys]
    norm_a = [normalize(field, value, codebook) for value in raw_a]
    norm_b = [normalize(field, value, codebook) for value in raw_b]
    raw_agreement, raw_kappa = cohens_kappa(raw_a, raw_b)
    norm_agreement, norm_kappa = cohens_kappa(norm_a, norm_b)
    results.append({
        'field': display_name,
        'field_key': field,
        'common_records': len(keys),
        'raw_agreement_rate': raw_agreement,
        'raw_cohens_kappa': raw_kappa,
        'normalized_agreement_rate': norm_agreement,
        'normalized_cohens_kappa': norm_kappa,
        'raw_agreement_percent': round(raw_agreement * 100, 1),
        'normalized_agreement_percent': round(norm_agreement * 100, 1),
        'normalized_cohens_kappa_3dp': round(norm_kappa, 3),
    })
    for key, ra, rb, na, nb in zip(keys, raw_a, raw_b, norm_a, norm_b):
        if na != nb:
            disagreements.append({
                'source_key': key,
                'field': display_name,
                'field_key': field,
                'coder_1_label': ra,
                'coder_2_label': rb,
                'normalized_coder_1_label': na,
                'normalized_coder_2_label': nb,
            })

with RESULTS_CSV.open('w', encoding='utf-8-sig', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=list(results[0]))
    writer.writeheader(); writer.writerows(results)
with DIFF_CSV.open('w', encoding='utf-8-sig', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=list(disagreements[0]))
    writer.writeheader(); writer.writerows(disagreements)
summary = {
    'first_rows': len(first),
    'second_rows': len(second),
    'common_rows': len(keys),
    'excluded_horizon_keys': ['r27'],
    'missing_source_key': 'r64',
    'results': results,
    'normalized_disagreements': len(disagreements),
}
RESULTS_JSON.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding='utf-8')
print(f'first coder rows = {len(first)}')
print(f'second coder rows = {len(second)}')
print(f'common records = {len(keys)}')
print('excluded horizon key = r27')
for result in results:
    print(f"{result['field']}: {result['normalized_agreement_percent']:.1f}% agreement, kappa={result['normalized_cohens_kappa_3dp']:.3f}")
