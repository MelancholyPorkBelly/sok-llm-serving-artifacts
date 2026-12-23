# 最新修订交付物

本目录包含按审计意见完成的匿名双盲版本、源文件和一致性检查材料。

- `source_latest/sok_en_v9_latest.pdf` 是最新修订 PDF
- `source_latest/sok_en_v9_latest_source.zip` 是 LaTeX 源文件、附录矩阵、校验脚本和计算数据
- `source_latest/p1_1_master_coded_taxonomy.csv` 是 210 条 canonical coding matrix
- `source_latest/p1_1_security_evidence_subset.csv` 是从同一 canonical source 生成的 85 条 security-evidence 子集
- `source_latest/p1_2_calculation_summary.csv` 是 MoEcho 条件先验敏感性汇总
- `final_consistency_check.md` 是最终一致性检查报告
- `modification_comparison.md` 是评审问题逐项处理结果

编码流程为两名编码者使用统一 codebook 独立编码 210 条 archival records。Cohen's kappa 使用仲裁前标签计算，最终矩阵使用仲裁后的标签。SparSEEty 在第二编码文件中保留为 `r27`，但作为 horizon signal 排除在 210 条和 κ 计算之外。当前 Counterfactual verdict 的 κ 为 0.962。canonical source 不含 `r64`，不人为补造该编号。

论文中的 Supplementary Materials 使用匿名链接

`https://anonymous.4open.science/r/sok-llm-serving-artifacts-C58F/`

P1-2 的 matched prior-only baseline 仍不可获得，论文只报告 conditional prior-sensitivity bounds。三项原位评测协议仍属于 future work，没有被写成已完成实验。
