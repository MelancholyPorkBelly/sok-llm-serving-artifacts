# 第二编码者一致性与审议报告

完成日期：2026-12-23

两位编码者均完成 86 条安全证据记录。第二编码文件在锁定前未查看第一轮编码。以下一致率和 Cohen's kappa 均为审议前结果。

## 逐字段结果

|字段|一致率|Cohen's kappa|说明|
|---|---:|---:|---|
|`role_in_sok`|96.5%|0.934|nominal|
|`observer_tier`|66.3%|0.570|nominal|
|`scope_class`|87.2%|0.809|nominal|
|`counterfactual_verdict`|83.7%|0.764|nominal|
|`attribution_status`|79.1%|0.680|nominal|
|`prior_baseline_status`|95.3%|0.913|nominal|

`variation_source` 是多标签字段。按标签集合完全相同计算，一致率为 `52.3%`。按 6 个标签分别计算二元 κ，宏平均为 `0.667`。

## 解释

- 角色、scope 和 prior-baseline 的一致性较高。
- observer tier、attribution 和 counterfactual 仍有需要审议的边界差异。
- variation source 的差异主要来自一位编码者只保留主机制，另一位编码者保留组合机制。
- 第二编码者的证据笔记有不少只定位到摘要页，因此不能直接覆盖已有的全文定位。

## 本次作者审议采用的明确修正

1. `r30` 的 variation source 改为 `state reuse/cache`，因为该文直接研究 KV-cache 状态访问，未证明另一个独立的调度信道。
2. `r175` 的 observer tier 改为 `A4`，因为该文明确是远程 TCP timing attack。
3. `r146` 改为 `attack/audit` 和 `Transferred Non-LLM Primitive`，因为正文报告攻击者从时间测量中推断敏感属性。
4. `r170` 改为 `benchmark/evaluation` 和 `Benchmark / evaluation context`，因为 Athena 是传输层侧信道检测与量化框架。
5. 其他冲突保留 canonical 值，并在 `second_coder_disagreements.csv` 中保留第二编码者值、定位和保留理由，避免把摘要级证据误当作全文裁决。

原始第二编码文件保存在 `p1_1_second_coder_86.csv`，证据笔记保存在 `second_coder_evidence_notes.csv`。
