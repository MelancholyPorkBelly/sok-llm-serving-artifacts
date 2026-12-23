# 211 条第二编码比较报告

本报告比较 canonical matrix 与第二位研究者提交的 211 行独立编码。第二编码文件和完成信息显示已锁定，未将第二编码标签自动覆盖 canonical 标签。`needs_adjudication=yes` 的记录仍保留为待审议信号。

- 比较记录：211 条，主键交集：211 条
- 第二编码者标记待审议：58/211 条
- canonical 角色计数：{'mechanism/performance': 110, 'attack/audit': 39, 'defense': 44, 'survey/SoK': 7, 'benchmark/evaluation': 11}
- 规范化规则：只合并同义状态标签，例如 mechanism/background 与 mechanism/performance study、defense evaluation 与 defense study、survey/systematization 与 survey/SoK。实质性标签差异不合并。

| 字段 | 原始完全一致率 | 规范化一致率 | Cohen's κ | 说明 |
|---|---:|---:|---:|---|
| `role_in_sok` | 88.6% | 88.6% | 0.825 | 规范化后仍有 24 条不同 |
| `variation_source` | 56.9% | 56.9% | 0.490 | 规范化后仍有 91 条不同 |
| `observer_tier` | 52.1% | 52.1% | 0.260 | 规范化后仍有 101 条不同 |
| `scope_class` | 82.9% | 85.3% | 0.782 | 规范化后仍有 31 条不同 |
| `counterfactual_verdict` | 11.4% | 81.0% | 0.721 | 规范化后仍有 40 条不同 |
| `attribution_status` | 30.8% | 89.1% | 0.671 | 规范化后仍有 23 条不同 |
| `prior_baseline_status` | 35.5% | 92.4% | 0.782 | 规范化后仍有 16 条不同 |
| `variation_source` exact set | 56.9% | 56.9% | — | 多标签集合完全一致 |
| `variation_source` binary macro | 90.8% | 90.8% | 0.582 | 六个标签逐一计算后取宏平均 |

## 解释

角色、scope、counterfactual、attribution 和 prior-baseline 的规范化结果可以作为 211 条全语料的预审议信度报告。Observer tier κ 较低，variation source 的多标签集合一致率也有限，说明这些字段仍需要更细的判定规则和逐条审议。58 条记录被第二编码者标记为 `needs_adjudication=yes`，不能把预审议结果写成最终共识标签。

完整分歧逐字段记录见 `second_coder_adjudication_log_211.csv`。该日志保留 canonical 值和第二编码值，不虚构证据，也不以自动规则代替研究者审议。
