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
second_coder = read_csv('p1_1_second_coder_86.csv')
second_coder_211 = read_csv('p1_1_second_coder_211.csv')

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

source_keys = [r['cite_key'] for r in master]
assert 'r64' not in source_keys
assert source_keys[:63] == [f'r{i}' for i in range(1, 64)]
assert source_keys[63:] == [f'r{i}' for i in range(65, 213)]

assert len(summary) == 4, len(summary)
assert {'condition', 'n', 'correct', 'm1', 'raw_wilson_ci_m1', 'conditional_m0', 'delta_m', 'uniform_shifted_interval', 'status'} <= set(summary[0])
assert len(second_coder) == 86, len(second_coder)
assert len({r['cite_key'] for r in second_coder}) == 86
assert set(r['cite_key'] for r in second_coder) == set(r['cite_key'] for r in subset)
for r in second_coder:
    assert all(str(r.get(k, '')).strip() for k in ['role_in_sok', 'variation_source', 'observer_tier',
                                                     'scope_class', 'counterfactual_verdict',
                                                     'attribution_status', 'prior_baseline_status'])
assert len(second_coder_211) == 211, len(second_coder_211)
assert len({r['source_key'] for r in second_coder_211}) == 211
assert set(r['source_key'] for r in second_coder_211) == set(r['cite_key'] for r in master)
for r in second_coder_211:
    assert all(str(r.get(k, '')).strip() for k in ['role_in_sok', 'variation_source', 'observer_tier',
                                                     'scope_class', 'counterfactual_verdict',
                                                     'attribution_status', 'prior_baseline_status'])
agreement_211 = (ROOT / 'second_coder_agreement_211.csv').read_text(encoding='utf-8-sig')
assert 'observer_tier' in agreement_211 and '0.2602' in agreement_211
assert 'variation_source_binary_macro' in agreement_211 and '0.5824' in agreement_211
comparison_211 = (ROOT / 'second_coder_comparison_report_211.md').read_text(encoding='utf-8')
assert '58/211' in comparison_211
bridge_tex = (ROOT / 'en_master_taxonomy.tex').read_text(encoding='utf-8')
assert 'Defense (see Table' not in bridge_tex
assert "Defense boundary:" in bridge_tex
assert by_key['r30']['variation_source'] == 'state reuse/cache'
assert by_key['r146']['role_in_sok'] == 'attack/audit'
assert by_key['r170']['role_in_sok'] == 'benchmark/evaluation'
assert by_key['r175']['observer_tier'] == 'A4'
assert set(['r149', 'r152', 'r170']) <= set(r['cite_key'] for r in subset if r['role_in_sok'] == 'benchmark/evaluation')
assert r'95\% CI for raw AUC' in (ROOT / 'en810.tex').read_text(encoding='utf-8')
assert '269/630 = 42.7\\% (exact CP 95\\% CI [38.8\\%, 46.7\\%])' in (ROOT / 'en810.tex').read_text(encoding='utf-8')
en123 = (ROOT / 'en123.tex').read_text(encoding='utf-8')
en810 = (ROOT / 'en810.tex').read_text(encoding='utf-8')
en45 = (ROOT / 'en45.tex').read_text(encoding='utf-8')
assert r'\cite{r149,r152,r170}' in en123
assert '211-row pre-adjudication agreement' in en123
assert 'machine-assisted 211-row draft' not in en123
assert 'remaining 125 corpus records remain single-coded' not in en810
assert 'All 211 corpus rows received an independent second coding pass' in en810
assert r'Guardian~\cite{r161}' in en810 and r'Guardian~\cite{r160}' not in en810
references = (ROOT / 'references.tex').read_text(encoding='utf-8')
guardian_block = references[references.index('\\bibitem{r161}'):references.index('\\bibitem{r162}')]
assert 'Guardian: Safe GPU Sharing' in guardian_block
assert r'$A3 \supseteq A2$' in en810
assert 'Zhang et al. (arXiv:2412.15431)' in en45
assert 'two emerging non-archival preprints target this surface' in en45
assert '10.18653/v1/2026.emnlp-main.585' in references

print('PASS')
print('master rows = 211')
print('security-evidence rows = 86')
print('shared IDs = 86')
print('role counts = 39 attack/audit, 44 defense, 3 benchmark/evaluation')
print('required-field blanks = 0')
print('missing r64 = true')
print('source-key shift starts at record index 64')
print('field schemas identical = true')
print('Table XXVI = MoEcho conditional calculation; Table XXVII = Pang ten-curve audit')
print('P1-2 placeholders = 0; bridge attribution column = present')
print('second coder rows = 86 bridge + 211 full corpus; raw independent files present')
print('defense boundaries = row-specific; no blanket Table XI cross-reference')
