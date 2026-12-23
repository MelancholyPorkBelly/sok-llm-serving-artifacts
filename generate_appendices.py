from __future__ import annotations
import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
CANONICAL = BASE / 'p1_1_master_coded_taxonomy.csv'
FULL_OUT = BASE / 'en_full_corpus.tex'
BRIDGE_OUT = BASE / 'en_master_taxonomy.tex'
SUBSET_OUT = BASE / 'p1_1_security_evidence_subset.csv'

REQUIRED = ['manuscript_ref', 'cite_key', 'role_in_sok', 'variation_source',
            'observer_tier', 'counterfactual_verdict', 'attribution_status',
            'prior_baseline_status']
ROLE_DISPLAY = {
    'attack/audit': 'Attack/audit',
    'defense': 'Defense',
    'benchmark/evaluation': 'Benchmark',
    'mechanism/performance': 'Mechanism',
    'survey/SoK': 'Survey',
}
SCOPE_DISPLAY = {
    'Core LLM-Serving Indirect Side Channel': 'Core indirect',
    'Adjacent LLM Security Threat': 'Adjacent threat',
    'Transferred Non-LLM Primitive': 'Transferred primitive',
    'Defense / mitigation context': 'Defense',
    'Benchmark / evaluation context': 'Benchmark',
}

def tex(s: object) -> str:
    s = '' if s is None else str(s)
    for a, b in [('&', r'\&'), ('%', r'\%'), ('#', r'\#'), ('_', r'\_'),
                 ('{', r'\{'), ('}', r'\}'), ('^', r'\textasciicircum{}')]:
        s = s.replace(a, b)
    s = s.replace('; ', ';\\newline ')
    s = s.replace('/', r'/\allowbreak ')
    s = s.replace('-', r'-\allowbreak ')
    return s

def short_title(s: str, max_chars: int = 52) -> str:
    return s if len(s) <= max_chars else s[:max_chars].rstrip() + r'\ldots'

with CANONICAL.open(encoding='utf-8-sig', newline='') as f:
    rows = list(csv.DictReader(f))
if len(rows) != 211:
    raise SystemExit(f'canonical row count is {len(rows)}, expected 211')
if len({r['manuscript_ref'] for r in rows}) != 211:
    raise SystemExit('manuscript_ref is not unique')
missing = [f for f in REQUIRED if f not in rows[0]]
if missing:
    raise SystemExit(f'missing required fields: {missing}')
blank = [(r['manuscript_ref'], f) for r in rows for f in REQUIRED if not str(r.get(f, '')).strip()]
if blank:
    raise SystemExit(f'blank required values: {blank[:5]}')

security = [r for r in rows if r['role_in_sok'] in {'attack/audit', 'defense', 'benchmark/evaluation'}]
if len(security) != 94:
    raise SystemExit(f'role subset has {len(security)} rows, expected 94')
security = [r for r in security if r['role_in_sok'] == 'attack/audit' or
            r['role_in_sok'] == 'defense' or
            (r['role_in_sok'] == 'benchmark/evaluation' and r['scope_class'] == 'Benchmark / evaluation context')]
if len(security) != 94:
    raise SystemExit(f'filtered security rows has {len(security)}, expected 94')
# The 86-row bridge is attacks/audits, defenses, and three empirical boundary benchmarks.
bench_boundary_keys = {'r149', 'r152', 'r170'}
security = [r for r in security if r['role_in_sok'] != 'benchmark/evaluation' or r['cite_key'] in bench_boundary_keys]
if len(security) != 86:
    raise SystemExit(f'bridge rows has {len(security)}, expected 86')

with SUBSET_OUT.open('w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader(); w.writerows(security)

def role_value(r):
    return ROLE_DISPLAY[r['role_in_sok']]
def source_value(r):
    return r['variation_source']
def observer_value(r):
    return r['observer_tier']
def scope_value(r):
    return SCOPE_DISPLAY.get(r['scope_class'], r['scope_class'])
def isolation_value(r):
    x = r['isolation_tier_precise']
    if r['role_in_sok'] == 'defense':
        # The bridge must remain row-specific.  The representative defense
        # table contains only a small sample and cannot serve as a blanket
        # cross-reference for all 44 defense records.
        parts = [p.strip() for p in r['variation_source'].split(';') if p.strip()]
        boundary = {
            'state reuse/cache': 'cross-tenant state/batch',
            'scheduling/input-dependent execution': 'shared scheduling/batch',
            'hardware/isolation': 'shared hardware',
            'network/delivery': 'network/delivery',
            'cryptographic/private inference': 'cryptographic/private inference',
        }
        labels = [boundary.get(p, p) for p in parts]
        if labels:
            return 'Defense boundary: ' + '; '.join(labels)
        return 'Defense boundary: source-specific intervention'
    return x
def attribution_bridge_value(r):
    value = r['attribution_status']
    compact = {
        'Content recovery reported; open-population user attribution untested': 'CR; attr. untested',
        'Cross-session trait inference requires supplied session linkage; shared-gateway attribution untested': 'Session link required',
        'Not established in source record': 'Not established',
        'Not applicable (defense study)': 'N/A',
        'Not applicable (benchmark/metric)': 'N/A',
        'Not assessed (background record)': 'Not assessed',
    }
    return compact.get(value, value)

def prior_bridge_value(r):
    if r['role_in_sok'] == 'defense': return '--'
    if r['role_in_sok'] == 'benchmark/evaluation': return 'Not assessed'
    if r['prior_baseline_status'].startswith('No matched prior-only'):
        return 'No matched prior'
    return r['prior_baseline_status']

# Complete matrix. Record index is the stable presentation index. Source key is preserved as-is.
fields = ['manuscript_ref', 'cite_key', 'role_in_sok', 'variation_source', 'observer_tier',
          'counterfactual_verdict', 'attribution_status', 'prior_baseline_status']
chunks = [rows[i:i+32] for i in range(0, len(rows), 32)]
parts = []
for ci, chunk in enumerate(chunks, 1):
    first, last = (ci-1)*32+1, min(ci*32, len(rows))
    parts.append(r'''\begin{table*}[t]
\centering
\caption{Complete 211-record coding matrix (rows %d--%d of 211)}
\label{tab:full-matrix-%d}
\tiny\sloppy\setlength{\tabcolsep}{1.5pt}\renewcommand{\arraystretch}{0.92}
\begin{tabularx}{\textwidth}{@{}rL{.065\textwidth}L{.105\textwidth}L{.14\textwidth}L{.075\textwidth}L{.17\textwidth}L{.21\textwidth}Y@{}}
\toprule
\textbf{Record index} & \textbf{Source key} & \textbf{Role} & \textbf{Variation source} & \textbf{Observer tier} & \textbf{Counterfactual verdict} & \textbf{Attribution status} & \textbf{Prior-baseline status}\\
\midrule
''' % (first, last, ci))
    for r in chunk:
        vals = [str(r['manuscript_ref']), tex(r['cite_key']), tex(role_value(r)), tex(source_value(r)),
                tex(observer_value(r)), tex(r['counterfactual_verdict']), tex(r['attribution_status']),
                tex(r['prior_baseline_status'])]
        parts.append(' & '.join(vals) + r'\\')
    parts.append(r'''\bottomrule
\end{tabularx}
\end{table*}
''')
FULL_OUT.write_text('\n'.join(parts), encoding='utf-8')

# Security-evidence bridge from the same canonical rows.
chunks = [security[i:i+22] for i in range(0, len(security), 22)]
parts = []
for ci, chunk in enumerate(chunks, 1):
    first, last = (ci-1)*22+1, min(ci*22, len(security))
    parts.append(r'''\begin{table*}[t]
\centering
\caption{Security-evidence taxonomy (records %d--%d of 86; generated from the canonical 211-record source)}
\label{tab:master-taxonomy-%d}
\tiny\sloppy\setlength{\tabcolsep}{1.2pt}\renewcommand{\arraystretch}{1.0}
\begin{tabularx}{\textwidth}{@{}rL{.05\textwidth}L{.18\textwidth}L{.07\textwidth}L{.08\textwidth}L{.13\textwidth}L{.06\textwidth}L{.13\textwidth}L{.13\textwidth}Y@{}}
\toprule
\textbf{Record index} & \textbf{Source key} & \textbf{Study} & \textbf{Role} & \textbf{Scope} & \textbf{Variation source} & \textbf{Observer} & \textbf{Attribution} & \textbf{Isolation tier} & \textbf{Prior}\\
\midrule
''' % (first, last, ci))
    for r in chunk:
        vals = [tex(r['manuscript_ref']), tex(r['cite_key']), tex(short_title(r['title'])), tex(role_value(r)), tex(scope_value(r)),
                tex(source_value(r)), tex(observer_value(r)), tex(attribution_bridge_value(r)), isolation_value(r), tex(prior_bridge_value(r))]
        parts.append(' & '.join(vals) + r'\\')
    parts.append(r'''\bottomrule
\end{tabularx}
\tnote{Attribution uses compact status labels. `CR' denotes content recovery; `attr. untested' denotes that open-population user attribution was not evaluated. For defense rows, `Defense boundary' is an analytical mapping from the row's variation source. It does not imply that the row appears in the representative defense table.}
\end{table*}
''')
BRIDGE_OUT.write_text('\n'.join(parts), encoding='utf-8')
print(f'generated canonical rows={len(rows)} bridge={len(security)}')
