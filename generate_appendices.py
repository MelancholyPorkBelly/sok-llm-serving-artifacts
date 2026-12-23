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

SHORT_TITLES = {
    'r4': 'What Was Your Prompt?', 'r5': 'MoEcho',
    'r8': 'I Know What You Asked', 'r9': 'Auditing Prompt Caching',
    'r10': 'From Length to Content', 'r11': 'TDXRay',
    'r12': 'I Know What You Said', 'r13': 'Behind Bars',
    'r14': 'Cache Partitioning', 'r15': 'CacheSolidarity',
    'r16': 'NetShaper', 'r17': 'Pacer',
    'r30': 'Shadow in the Cache', 'r31': 'Prompt Inference Attack',
    'r32': 'Depth Gives a False Sense of Privacy', 'r33': 'Game of Arrows',
    'r34': 'Shuffling Defense', 'r35': 'Semantic Cache Poisoning',
    'r36': 'Key Collision Attack', 'r37': 'HijackKV',
    'r38': 'Architectural Backdoors', 'r39': 'Inference-System Fingerprinting',
    'r40': 'GPU Electromagnetic Snooping', 'r41': 'NVBleed',
    'r42': 'Network-Level Prompt and Trait Leakage', 'r63': 'Early Bird',
    'r65': 'InputSnatch', 'r79': 'Approximate Cache Attacks',
    'r80': 'MeanCache', 'r81': 'vCache', 'r82': 'Cache Me, Catch You',
    'r83': 'LaCache', 'r146': 'Timing Channels in Adaptive NNs',
    'r147': 'Distributed Multi-Exit Privacy', 'r148': 'Invalidate+Compare',
    'r149': 'GPU Cache Eviction Hints', 'r151': 'TEE Neural-Network Ciphertexts',
    'r152': 'Confidential LLM Inference', 'r153': 'Graviton',
    'r154': 'ACAI', 'r156': 'Confidential Cloud LLM Inference',
    'r163': 'TIMESLICE-SANDWICH', 'r164': 'Virtual-GPU TLB Attacks',
    'r165': 'Spy in the GPU-box', 'r166': 'Leaky Buddies',
    'r167': 'Encrypted VoIP Phrase Leakage', 'r168': 'Web-App Side Channels',
    'r169': 'Voice-Assistant Fingerprinting', 'r170': 'Athena',
    'r171': 'Traffic Fingerprinting', 'r172': 'Robust WF Representation',
    'r174': 'Website-Fingerprinting Assumptions', 'r175': 'TCP Timestamp Timing',
    'r176': 'PlanetServe', 'r178': 'Time Protection', 'r179': 'Cloud CPU Isolation',
    'r180': 'TimeCache', 'r181': 'DAWG', 'r182': 'Chunked-Cache',
    'r183': 'HybCache', 'r184': 'Composable Cachelets',
    'r185': 'LLC Cache-Coloring Defense', 'r186': 'Duppel',
    'r187': 'DAGguise', 'r188': 'GPUGuard', 'r189': 'Embedding Side-Channel Protection',
    'r190': 'Traffic Morphing', 'r193': 'Efficient WF Defense',
    'r194': 'Walkie-Talkie', 'r195': 'Surakav', 'r196': 'RegulaTor',
    'r197': 'Zero-Delay WF Defense', 'r198': 'Application-Layer WF Defense',
    'r199': 'QCSD', 'r200': 'Constrained Object Padding',
    'r201': 'TEE Stream Side-Channel Mitigation', 'r202': 'Predictive Timing Mitigation',
    'r203': 'Quantitative Timing Mitigation', 'r204': 'FRUGAL',
    'r205': 'SMASH', 'r206': 'BumbleBee', 'r207': 'Nimbus',
    'r208': 'Hybrid CKKS/MPC Inference', 'r209': 'MPCache', 'r210': 'Cachemir',
}

def short_title(s: str, cite_key: str = '', max_chars: int = 52) -> str:
    if cite_key in SHORT_TITLES:
        return SHORT_TITLES[cite_key]
    if len(s) <= max_chars:
        return s
    # Never cut a title in the middle of a word.
    cut = s[:max_chars].rsplit(' ', 1)[0].rstrip(' ,:;-')
    return cut + r'\ldots'

def compact_variation(value: str) -> str:
    labels = {
        'state reuse/cache': 'cache',
        'scheduling/input-dependent execution': 'execution',
        'hardware/isolation': 'hardware',
        'network/delivery': 'network',
        'cryptographic/private inference': 'crypto',
    }
    return '+'.join(labels.get(part.strip(), part.strip())
                   for part in value.split(';') if part.strip())

def compact_scope(value: str) -> str:
    return {
        'Core LLM-Serving Indirect Side Channel': 'core',
        'Adjacent LLM Security Threat': 'adjacent',
        'Transferred Non-LLM Primitive': 'transferred',
        'Defense / mitigation context': 'defense',
        'Benchmark / evaluation context': 'benchmark',
    }.get(value, 'background')

with CANONICAL.open(encoding='utf-8-sig', newline='') as f:
    rows = list(csv.DictReader(f))
if len(rows) != 210:
    raise SystemExit(f'canonical row count is {len(rows)}, expected 210')
if len({r['manuscript_ref'] for r in rows}) != 210:
    raise SystemExit('manuscript_ref is not unique')
missing = [f for f in REQUIRED if f not in rows[0]]
if missing:
    raise SystemExit(f'missing required fields: {missing}')
blank = [(r['manuscript_ref'], f) for r in rows for f in REQUIRED if not str(r.get(f, '')).strip()]
if blank:
    raise SystemExit(f'blank required values: {blank[:5]}')

security = [r for r in rows if r['role_in_sok'] in {'attack/audit', 'defense', 'benchmark/evaluation'}]
if len(security) != 93:
    raise SystemExit(f'role subset has {len(security)} rows, expected 93')
security = [r for r in security if r['role_in_sok'] == 'attack/audit' or
            r['role_in_sok'] == 'defense' or
            (r['role_in_sok'] == 'benchmark/evaluation' and r['scope_class'] == 'Benchmark / evaluation context')]
if len(security) != 93:
    raise SystemExit(f'filtered security rows has {len(security)} rows, expected 93')
# The 85-row bridge is attacks/audits, defenses, and three empirical boundary benchmarks.
bench_boundary_keys = {'r146', 'r149', 'r152'}
security = [r for r in security if r['role_in_sok'] != 'benchmark/evaluation' or r['cite_key'] in bench_boundary_keys]
if len(security) != 85:
    raise SystemExit(f'bridge rows has {len(security)}, expected 85')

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

# Compact full-corpus index. The complete row-level fields remain in the canonical CSV.
# Sort by role for a compact, auditable appendix index while retaining the stable record index.
role_order = {'attack/audit': 0, 'defense': 1, 'benchmark/evaluation': 2,
              'mechanism/performance': 3, 'survey/SoK': 4}
index_rows = sorted(rows, key=lambda r: (role_order.get(r['role_in_sok'], 9), int(r['manuscript_ref'])))
chunks = [index_rows[i:i+60] for i in range(0, len(index_rows), 60)]
parts = []
for ci, chunk in enumerate(chunks, 1):
    first, last = (ci-1)*60+1, min(ci*60, len(index_rows))
    parts.append(r'''\begin{table*}[t]
\centering
\caption{Compact role-grouped index of the 210-record corpus (index rows %d--%d; full coded fields in the canonical CSV)}
\label{tab:full-matrix-%d}
\tiny\sloppy\setlength{\tabcolsep}{2pt}\renewcommand{\arraystretch}{0.88}
\begin{tabularx}{\textwidth}{@{}rL{.10\textwidth}L{.18\textwidth}L{.22\textwidth}Y@{}}
\toprule
\textbf{Record index} & \textbf{Source key} & \textbf{Role} & \textbf{Variation} & \textbf{Scope class}\\
\midrule
''' % (first, last, ci))
    for r in chunk:
        vals = [str(r['manuscript_ref']), tex(r['cite_key']), tex(role_value(r)),
                tex(compact_variation(r['variation_source'])), tex(compact_scope(r['scope_class']))]
        parts.append(' & '.join(vals) + r'\\')
    parts.append(r'''\bottomrule
\end{tabularx}
\tnote{This is a compact index grouped by corpus role. The canonical CSV retains the full variation, observer, counterfactual, attribution, and prior-baseline fields for all 210 rows.}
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
\caption{Security-evidence taxonomy (records %d--%d of 85; generated from the canonical 210-record source)}
\label{tab:master-taxonomy-%d}
\tiny\sloppy\setlength{\tabcolsep}{1.2pt}\renewcommand{\arraystretch}{1.0}
\begin{tabularx}{\textwidth}{@{}rL{.05\textwidth}L{.18\textwidth}L{.07\textwidth}L{.08\textwidth}L{.13\textwidth}L{.06\textwidth}L{.13\textwidth}L{.13\textwidth}Y@{}}
\toprule
\textbf{Record index} & \textbf{Source key} & \textbf{Study} & \textbf{Role} & \textbf{Scope} & \textbf{Variation source} & \textbf{Observer} & \textbf{Attribution} & \textbf{Isolation tier} & \textbf{Prior}\\
\midrule
''' % (first, last, ci))
    for r in chunk:
        vals = [tex(r['manuscript_ref']), tex(r['cite_key']), tex(short_title(r['title'], r['cite_key'])), tex(role_value(r)), tex(scope_value(r)),
                tex(source_value(r)), tex(observer_value(r)), tex(attribution_bridge_value(r)), isolation_value(r), tex(prior_bridge_value(r))]
        parts.append(' & '.join(vals) + r'\\')
    parts.append(r'''\bottomrule
\end{tabularx}
\tnote{Attribution uses compact status labels. `CR' denotes content recovery; `attr. untested' denotes that open-population user attribution was not evaluated. For defense rows, `Defense boundary' is an analytical mapping from the row's variation source. It does not imply that the row appears in the representative defense table.}
\end{table*}
''')
BRIDGE_OUT.write_text('\n'.join(parts), encoding='utf-8')
print(f'generated canonical rows={len(rows)} bridge={len(security)}')

