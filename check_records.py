from __future__ import annotations
from collections import Counter
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent


def read_csv(name: str) -> list[dict[str, str]]:
    with (ROOT / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


master = read_csv('p1_1_master_coded_taxonomy.csv')
matrix = read_csv('p1_1_210_coding_matrix.csv')
subset_name = 'p1_1_security_evidence_subset.csv' if (ROOT / 'p1_1_security_evidence_subset.csv').exists() else 'p1_1_master_taxonomy_attack_defense.csv'
subset = read_csv(subset_name)
summary = read_csv('p1_2_calculation_summary.csv')
second = read_csv('p1_1_second_coder_raw_211.csv')
agreement = read_csv('interrater_agreement_results.csv')

required = {
    'manuscript_ref', 'cite_key', 'variation_source', 'observer_tier',
    'counterfactual_verdict', 'attribution_status', 'prior_baseline_status',
    'role_in_sok',
}
assert len(master) == 210, len(master)
assert len(matrix) == 210, len(matrix)
assert len(subset) == 86, len(subset)
assert set(master[0]) >= required, sorted(required - set(master[0]))
assert set(matrix[0]) == set(master[0]), 'matrix schema differs from canonical source'
assert set(subset[0]) == set(master[0]), 'subset schema differs from canonical source'
assert len({r['manuscript_ref'] for r in master}) == 210
assert len({r['cite_key'] for r in master}) == 210
assert all(all(str(r.get(k, '')).strip() for k in required) for r in master)
assert [int(r['manuscript_ref']) for r in master] == list(range(1, 211))
assert [int(r['manuscript_ref']) for r in matrix] == list(range(1, 211))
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
assert r'\thdr{Attribution}' in (ROOT / 'en_master_taxonomy.tex').read_text(encoding='utf-8')

roles = Counter(r['role_in_sok'] for r in subset)
assert roles == Counter({'attack/audit': 39, 'defense': 44, 'benchmark/evaluation': 3}), roles
assert {'r146', 'r149', 'r152'} <= {r['cite_key'] for r in subset if r['role_in_sok'] == 'benchmark/evaluation'}

source_keys = [r['cite_key'] for r in master]
assert 'r64' not in source_keys
assert source_keys[:26] == [f'r{i}' for i in range(1, 27)]
assert source_keys[26:62] == [f'r{i}' for i in range(28, 64)]
assert source_keys[62:] == [f'r{i}' for i in range(65, 213)]
assert 'r27' not in source_keys

assert len(second) == 211, len(second)
assert len({r['source_key'] for r in second}) == 211
assert 'r27' in {r['source_key'] for r in second}
assert 'r64' not in {r['source_key'] for r in second}
assert len(agreement) == 30, len(agreement)
assert {r['field'] for r in agreement} == {'Role', 'Scope class', 'Counterfactual verdict', 'Attribution status', 'Prior-baseline status', 'Observer tier'}
assert all(float(r['normalized_agreement']) > 0 for r in agreement)
assert len(summary) == 4, len(summary)
assert {'condition', 'n', 'correct', 'm1', 'raw_wilson_ci_m1', 'conditional_m0', 'delta_m', 'uniform_shifted_interval', 'status'} <= set(summary[0])


assert matrix == master
assert subset == [r for r in master if r['role_in_sok'] in {'attack/audit','defense'} or r['cite_key'] in {'r146','r149','r152'}]
assert subset == read_csv('p1_1_master_taxonomy_attack_defense.csv')
assert Counter(r['role_in_sok'] for r in master)=={'attack/audit':39,'defense':44,'mechanism/performance':110,'benchmark/evaluation':11,'survey/SoK':6}
for flag in ('includes_attack_audit','includes_defense'):
    assert all(r[flag] in {'true','false',''} for r in master)
assert {r['cite_key'] for r in master if r['includes_defense']==r['includes_attack_audit']=='true'}=={'r30','r82','r147'}
assert all(r['includes_attack_audit']=='true' for r in master if r['role_in_sok']=='attack/audit')
assert all(r['includes_defense']=='true' for r in master if r['role_in_sok']=='defense')
assert by_key['r173']['role_in_sok']==by_key['r174']['role_in_sok']=='attack/audit'
assert by_key['r173']['transferred_non_llm']=='yes'
corpus=read_csv('corpus.csv')
meta=read_csv('reference_metadata.csv')
tags=read_csv('p1_1_topic_tags.csv')
ledger=read_csv('p1_1_acceptance_ledger.csv')
assert len(ledger)==len(corpus)==len(meta)==len(tags)==210
for a,t,c,m,entry in zip(master,tags,corpus,meta,ledger):
    assert all(a[f]==t[f] for f in ('evidence_role','includes_defense','includes_attack_audit','scope_class','cite_key','manuscript_ref'))
    assert a['title']==c['title']==t['title']==entry['title']
    assert a['cite_key']==m['cite_key']==c['cite_key']
    assert a['manuscript_ref']==c['ref_no']==m['manuscript_ref']==entry['manuscript_ref']
    assert t['matrix_id']==a['library_id']==c['library_no']==entry['library_id']
    assert all(m[f]==c[f] for f in ('pages','doi','record_url'))
    assert int(t['topic_count'])==len(t['domain_topics'].split(';'))
assert Counter(v.strip() for t in tags for v in t['domain_topics'].split(';'))=={
    'Scheduling and input-dependent execution':86,'State reuse and caching':61,
    'Hardware and isolation boundaries':44,'Network and streaming delivery':33,
    'Methodology and cross-cutting scope':19,'Cryptographic and private inference':7}
assert Counter(r['community'] for r in corpus)=={'Systems & Architecture':76,'Security & Privacy':72,'ML & NLP':56,'Networking & Web':6}
assert Counter(max(2021,int(r['year'])) for r in corpus)=={2021:26,2022:10,2023:12,2024:54,2025:45,2026:61,2027:2}
assert Counter(r['status_en'] for r in corpus)=={'Published':206,'Accepted':3,'Workshop program and paper':1}
pending={r['cite_key'] for r in corpus if r['status_en']=='Accepted'}
assert pending=={'r39','r83','r210'}
for keep,n,nb,na,nd,adj in [(True,210,86,39,44,11),(False,207,83,38,42,10)]:
    view=[r for r in master if keep or r['cite_key'] not in pending]
    evidence=[r for r in subset if keep or r['cite_key'] not in pending]
    assert (len(view),len(evidence))==(n,nb)
    assert Counter(r['role_in_sok'] for r in evidence)=={'attack/audit':na,'defense':nd,'benchmark/evaluation':3}
    assert [sum(r[f]=='yes' for r in view) for f in ['core_llm_indirect','adjacent_llm_threat','transferred_non_llm']]==[11,adj,17]
    core={r['cite_key'] for r in view if r['core_llm_indirect']=='yes'}
    assert core=={'r4','r5','r8','r9','r10','r11','r12','r13','r42','r63','r65'}
    cache={k for k in core if by_key[k]['counterfactual_verdict'].startswith('Requires Cross-Tenant')}
    assert cache=={'r8','r9','r63','r65'}
    tier2=core-cache
    tier3=tier2-{'r13'}
    tier4={k for k in tier3 if by_key[k]['observer_tier'] in ('A3','A4')}
    tier5={k for k in tier4 if by_key[k]['observer_tier']=='A4'}
    assert tier3-tier4=={'r5','r12'} and tier5=={'r4','r10','r42'}
    assert list(map(len,[core,tier2,tier3,tier4,tier5]))==[11,7,6,4,3]
    print(f'Corpus {n}, security {nb}, audits {na}, defenses {nd}, core 11, adjacent {adj}, transferred 17')
for r in read_csv('observations.csv')+read_csv('defense_evidence.csv'):
    assert (r['cite_key']=='r27' and not r['ref_no'] and r['population']=='horizon') or by_key[r['cite_key']]['manuscript_ref']==r['ref_no']
assert second==read_csv('p1_1_second_coder_raw.csv')
first={r['cite_key']:r for r in read_csv('first_coder_ratings.csv')}
assert set(first)==set(by_key)
assert len(read_csv('interrater_codebook.csv'))==52
assert Counter(int(r['n']) for r in agreement)=={n:6 for n in [210,85,38,86,39]}
diff=read_csv('interrater_disagreements.csv')
log=read_csv('adjudication_log.csv')
assert len(diff)==len(log)==63 and len(set(r['source_key'] for r in diff))==39
for d,l in zip(diff,log):
    assert all(d[k]==l[k] for k in d if k!='field_key')
    assert l['final_adjudicated_label']==first[l['source_key']][d['field_key']]
changes={(r['source_key'],r['field']):(r['original'],r['revised']) for r in read_csv('post_adjudication_changes.csv')}
assert changes=={(k,f):(r[f],by_key[k][f]) for k,r in first.items() for f in r if r[f]!=by_key[k][f]}
assert {k for k,f in changes}=={'r173'} and len(changes)==6
print('All shared fields identical. 250 domain assignments. Tier counts 11/7/6/4/3.')
print('Ratings 210 x 211, 210 paired. 63 adjudicated fields on 39 records. Subsequent review: r173 only.')
