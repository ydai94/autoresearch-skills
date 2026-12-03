# 项目配置模板（复制为 references/example_<项目>.md 填写）

- 项目：{PROJECT}
- 模型与冻结部分：{MODEL}（探针阶段原模型完全不动）
- 聚类单元（切数据与 bootstrap 用）：{CLUSTER_UNIT}
- 训练数据（不得含评测集）：{TRAIN_DATA}；留出方式：{SPLIT}
- 评测集（只用于最后的真训练验证）：{EVAL_SETS}
- 字节/预算口径：{BUDGET_RULE}
- 报告与台账规范：{RECORDS_RULE}

## 候选训练与前提
| 候选训练 | 目的（帮哪组题 / 哪种失败） | 要检验的前提 | X（候选表示） | B（基线表示） | Y（目标） | 内容对照 C |
|---|---|---|---|---|---|---|
| {TRAIN_1} | {PURPOSE_1} | {PREMISE_1} | {X_1} | {B_1} | {Y_1} | {C_1} |

## 表示怎么变成探针输入
- 多选题：每个选项一个向量（例如选项 token 在第 L 层读 X/B 后的隐藏状态均值），形状 (n, n_opt, d)，用 `mc_linear_*`。
- 集合输入（一组存储 token）：用 references/nonlinear_probe.md 的集合注意力探针，问题+选项作查询，X/B 的 token 作键值。
- 层：{LAYERS}；位置：{POSITIONS}

## 数据量档位
- 学习曲线训练样本数：{SIZES}（默认 100 / 300 / 1,000 / 3,000）
- 估计抽取成本：{COST}
