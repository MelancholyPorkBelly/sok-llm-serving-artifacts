import csv, json, hashlib
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parent
SECOND=ROOT/'p1_1_second_coder_211.csv'
CANON=ROOT/'p1_1_master_coded_taxonomy.csv'
OUT_AGREE=ROOT/'second_coder_agreement_211.csv'
OUT_LOG=ROOT/'second_coder_adjudication_log_211.csv'
OUT_REPORT=ROOT/'second_coder_comparison_report_211.md'

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def kappa(x,y):
    n=len(x); po=sum(a==b for a,b in zip(x,y))/n
    cx,cy=Counter(x),Counter(y); pe=sum(cx[k]*cy[k] for k in set(cx)|set(cy))/n**2
    return 1.0 if pe==1 else (po-pe)/(1-pe)
def agreement(x,y):return sum(a==b for a,b in zip(x,y))/len(x)

def normalize(field,value):
    v=(value or '').strip()
    if field=='scope_class' and v=='Survey / systematization context': v='Survey / SoK context'
    if field=='counterfactual_verdict':
        v=v.replace('Not assessed (mechanism/background)','Not applicable (mechanism/performance study)')
        v=v.replace('Not applicable (defense evaluation)','Not applicable (defense study)')
        v=v.replace('Not assessed (survey/SoK)','Not applicable (survey/SoK)')
        v=v.replace('Requires Shared Host / Dedicated Accelerator','Requires Shared Host or Accelerator')
    if field=='attribution_status':
        if v in {'Not assessed (background record)','Not applicable (mechanism/performance study)','Not applicable (defense study)','Not applicable (survey/SoK)','Not applicable (benchmark/metric)'}:
            v='Not applicable/non-target'
    if field=='prior_baseline_status':
        if v in {'Not assessed (background record)','Not applicable (mechanism/performance study)','Not applicable (defense study)','Not applicable (survey/SoK)','Not applicable (benchmark/metric)'}:
            v='Not applicable/non-target'
        if v.startswith('Uniform random prior'):
            v='No matched prior-only baseline reported in source record'
    return v

canon={r['cite_key']:r for r in read(CANON)}
second={r['source_key']:r for r in read(SECOND)}
keys=sorted(set(canon)&set(second),key=lambda x:int(x[1:]))
assert len(keys)==211
fields=['role_in_sok','variation_source','observer_tier','scope_class','counterfactual_verdict','attribution_status','prior_baseline_status']
rows=[]
metrics=[]
for f in fields:
    x=[canon[k].get(f,'') for k in keys]; y=[second[k].get(f,'') for k in keys]
    xn=[normalize(f,v) for v in x]; yn=[normalize(f,v) for v in y]
    exact=agreement(x,y); norm_agree=agreement(xn,yn); kap=kappa(xn,yn)
    metrics.append((f,exact,norm_agree,kap,sum(a!=b for a,b in zip(xn,yn))))
# variation is a multi-label field. Report exact set and macro binary kappa separately.
labels=['state reuse/cache','scheduling/input-dependent execution','network/delivery','hardware/isolation','cryptographic/private inference','background/other']
var_ks=[]; var_ag=[]
for label in labels:
    x=[label in (canon[k].get('variation_source','').split('; ')) for k in keys]
    y=[label in (second[k].get('variation_source','').split('; ')) for k in keys]
    var_ks.append(kappa(x,y));var_ag.append(agreement(x,y))
var_exact=agreement([canon[k].get('variation_source','') for k in keys],[second[k].get('variation_source','') for k in keys])
# write metrics
with OUT_AGREE.open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f);w.writerow(['field','exact_agreement','normalized_agreement','normalized_cohens_kappa','normalized_disagreements','normalization_note'])
    for f0,ex,na,ka,d in metrics:w.writerow([f0,f'{ex:.4f}',f'{na:.4f}',f'{ka:.4f}',d,'pre-specified synonym mapping' if ex!=na else 'none'])
    w.writerow(['variation_source_exact_set',f'{var_exact:.4f}',f'{var_exact:.4f}','',sum(canon[k].get('variation_source','')!=second[k].get('variation_source','') for k in keys),'multi-label exact set'])
    w.writerow(['variation_source_binary_macro',f'{sum(var_ag)/len(var_ag):.4f}',f'{sum(var_ag)/len(var_ag):.4f}',f'{sum(var_ks)/len(var_ks):.4f}','', 'macro-average across six binary labels'])
# disagreement log. Canonical values are retained pending source-based adjudication.
log_fields=['record_index','source_key','title','field','canonical_value','second_coder_value','normalized_canonical','normalized_second_coder','second_coder_needs_adjudication','decision','decision_note']
with OUT_LOG.open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=log_fields);w.writeheader()
    for k in keys:
      ca=canon[k]; se=second[k]
      for field in fields:
        cv=ca.get(field,'');sv=se.get(field,''); cn=normalize(field,cv);sn=normalize(field,sv)
        if cn!=sn:
          w.writerow({'record_index':ca['manuscript_ref'],'source_key':k,'title':ca['title'],'field':field,'canonical_value':cv,'second_coder_value':sv,'normalized_canonical':cn,'normalized_second_coder':sn,'second_coder_needs_adjudication':se.get('needs_adjudication',''),'decision':'canonical retained pending source-based adjudication','decision_note':'The independent pass supplies a disagreement signal. No label is replaced solely from this CSV; full-text evidence and the locator are required for adjudication.'})
# report
flagged=sum(second[k].get('needs_adjudication','').strip().lower()=='yes' for k in keys)
role_counts=Counter(canon[k]['role_in_sok'] for k in keys)
with OUT_REPORT.open('w',encoding='utf-8') as f:
 f.write('# 211 条第二编码比较报告\n\n')
 f.write('本报告比较 canonical matrix 与第二位研究者提交的 211 行独立编码。第二编码文件和完成信息显示已锁定，未将第二编码标签自动覆盖 canonical 标签。`needs_adjudication=yes` 的记录仍保留为待审议信号。\n\n')
 f.write(f'- 比较记录：211 条，主键交集：211 条\n- 第二编码者标记待审议：{flagged}/211 条\n- canonical 角色计数：{dict(role_counts)}\n- 规范化规则：只合并同义状态标签，例如 mechanism/background 与 mechanism/performance study、defense evaluation 与 defense study、survey/systematization 与 survey/SoK。实质性标签差异不合并。\n\n')
 f.write('| 字段 | 原始完全一致率 | 规范化一致率 | Cohen\'s κ | 说明 |\n|---|---:|---:|---:|---|\n')
 for f0,ex,na,ka,d in metrics:
  f.write(f'| `{f0}` | {ex:.1%} | {na:.1%} | {ka:.3f} | 规范化后仍有 {d} 条不同 |\n')
 f.write(f'| `variation_source` exact set | {var_exact:.1%} | {var_exact:.1%} | — | 多标签集合完全一致 |\n')
 f.write(f'| `variation_source` binary macro | {sum(var_ag)/len(var_ag):.1%} | {sum(var_ag)/len(var_ag):.1%} | {sum(var_ks)/len(var_ks):.3f} | 六个标签逐一计算后取宏平均 |\n\n')
 f.write('## 解释\n\n')
 f.write('角色、scope、counterfactual、attribution 和 prior-baseline 的规范化结果可以作为 211 条全语料的预审议信度报告。Observer tier κ 较低，variation source 的多标签集合一致率也有限，说明这些字段仍需要更细的判定规则和逐条审议。58 条记录被第二编码者标记为 `needs_adjudication=yes`，不能把预审议结果写成最终共识标签。\n\n')
 f.write('完整分歧逐字段记录见 `second_coder_adjudication_log_211.csv`。该日志保留 canonical 值和第二编码值，不虚构证据，也不以自动规则代替研究者审议。\n')
print('wrote',OUT_AGREE,OUT_LOG,OUT_REPORT)
