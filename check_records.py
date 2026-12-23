from __future__ import annotations
from collections import Counter
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent


def read_csv(name: str) -> list[dict[str, str]]:
    with (ROOT / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


master = read_csv('p1_1_master_coded_taxonomy.csv')
matrix = read_csv('p1_1_211_coding_matrix.csv')
subset_name = 'p1_1_security_evidence_subset.csv' if (ROOT / 'p1_1_security_evidence_subset.csv').exists() else 'p1_1_master_taxonomy_attack_defense.csv'
subset = read_csv(subset_name)
summary = read_csv('p1_2_calculation_summary.csv')

required = {
    'manuscript_ref', 'cite_key', 'variation_source', 'observer_tier',
    'counterfactual_verdict', 'attribution_status', 'prior_baseline_status',
    'role_in_sok',
}
assert len(master) == 211, len(master)
assert len(matrix) == 211, len(matrix)
assert len(subset) == 86, len(subset)
assert set(master[0]) >= required, sorted(required - set(master[0]))
assert set(matrix[0]) == set(master[0]), 'matrix schema differs from canonical source'
assert set(subset[0]) == set(master[0]), 'subset schema differs from canonical source'
assert len({r['manuscript_ref'] for r in master}) == 211
assert len({r['cite_key'] for r in master}) == 211
assert all(all(str(r.get(k, '')).strip() for k in required) for r in master)
assert [int(r['manuscript_ref']) for r in master] == list(range(1, 212))
assert [int(r['manuscript_ref']) for r in matrix] == list(range(1, 212))
assert set(r['manuscript_ref'] for r in subset) <= set(r['manuscript_ref'] for r in master)
assert len(set(r['manuscript_ref'] for r in subset)) == 86
# P1-2 coding integrity checks.
placeholder = 'Attribution claim requires full-text verification'
assert all(placeholder not in r['attribution_status'] for r in master)
by_key = {r['cite_key']: r for r in master}
assert by_key['r8']['attribution_status'] == 'Content recovery reported; open-population user attribution untested'
assert by_key['r42']['attribution_status'] == 'Cross-session trait inference requires supplied session linkage; shared-gateway attribution untested'
assert by_key['r152']['role_in_sok'] == 'benchmark/evaluation'
assert by_key['r152']['attribution_status'] == 'Not applicable (benchmark/metric)'
assert by_key['r15']['variation_source'] == 'state reuse/cache'
assert by_key['r16']['variation_source'] == 'network/delivery'
assert by_key['r17']['variation_source'] == 'network/delivery'
assert r'\textbf{Attribution}' in (ROOT / 'en_master_taxonomy.tex').read_text(encoding='utf-8')

roles = Counter(r['role_in_sok'] for r in subset)
assert roles == Counter({'attack/audit': 39, 'defense': 44, 'benchmark/evaluation': 3}), roles
assert {'r146', 'r149', 'r152'} <= {r['cite_key'] for r in subset if r['role_in_sok'] == 'benchmark/evaluation'}

source_keys = [r['cite_key'] for r in master]
assert 'r64' not in source_keys
assert source_keys[:63] == [f'r{i}' for i in range(1, 64)]
assert source_keys[63:] == [f'r{i}' for i in range(65, 213)]

assert len(summary) == 4, len(summary)
assert {'condition', 'n', 'correct', 'm1', 'raw_wilson_ci_m1', 'conditional_m0', 'delta_m', 'uniform_shifted_interval', 'status'} <= set(summary[0])

print('PASS')
print('master rows = 211')
print('security-evidence rows = 86')
print('shared IDs = 86')
print('role counts = 39 attack/audit, 44 defense, 3 benchmark/evaluation')
print('required-field blanks = 0')
print('missing r64 = true')
print('source-key shift starts at record index 64')
print('field schemas identical = true')
print('MoEcho table = tab:calculation-details conditional calculation; Pang table = tab:pang-ten-curves')
print('P1-2 placeholders = 0; bridge attribution column = present')
