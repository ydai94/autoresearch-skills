---
name: usable-information-probe
description: "训练前的可行性检验：不改原模型，用带对照的小探针测某个表示里有没有和目标（答案、证据内容、会不会被带偏）相关、且比基线多出来的可用信息，以及要多少数据才学得出来。方法：条件探针 / 条件 V-可用信息（Hewitt et al. 2021，Xu et al. 2020）、对照任务与选择性（Hewitt & Liang 2019）、最小描述长度在线编码与学习曲线（Voita & Titov 2020）、先过拟合小样本。附 kernel.py（多选题线性探针、按聚类留出的交叉熵、条件信息的 bootstrap、在线编码长度、学习曲线）和项目配置模板。Use before committing GPU to training a module, when an untrained readout of a representation fails and you need to know whether the information is absent or just unreadable, or when asked whether training is feasible / how much data it needs — e.g. 训练可行性, 能不能训出来, 表示里有没有信息, 要多少数据, 探针, probe, usable information, V-information, MDL probe, conditional probing, learning curve, 这个表示有没有用."
---

# 可用信息探针：训练前先测前提

## 为什么
“不训练直接用，准确率没涨”只说明**模型现在读不出来**，不说明**表示里没有信息**。反过来，“训练后涨了”也可能只是学到了先验或通用增益。决定花 GPU 训练之前，先回答两个问题：
1. 这个表示 X 里，有没有基线 B 里没有、且和目标 Y 相关的信息？
2. 这部分信息要多少训练数据才学得出来？
这两件事可以只用小探针、冻结原模型来测。

## 第 0 步：先写清目的（不写不开工）
把项目配置（`references/config_template.md`）里的这张表填完，每行一种候选训练：

| 候选训练 | 目的（帮哪组题 / 哪种失败） | 要检验的前提 | X（候选表示） | B（基线表示） | Y（目标） | 内容对照 C |
|---|---|---|---|---|---|---|

- 目标 Y 优先用无需人工标注或按来源可得的信号（正确选项、证据时段、来源段落），慎用自造问答。
- 每个前提都要能被“探针不比对照好”否定。

## 第 1 步：抽表示与切数据
- 抽出每个样本的 X、B（同一前向里存，避免作业间数值噪声）。字节要对齐：X+B 与“同字节全给 B”要能比。
- 按聚类单元（视频 / 文档 / 用户）切训练与留出集；评测基准不参与训练。
- 记录每个样本的聚类 id，后面 bootstrap 用。

## 第 2 步：探针与对照（固定超参，所有条件相同）
条件（都在留出集上算交叉熵，单位 nat）：
- **空输入**：只用标签先验（或只给问题文字）。
- **只 B**、**只 X**、**B + X**。
- **B + 别处的 X**（内容对照：换成另一聚类单元同位置的 X）。
- **打乱标签**（对照任务：衡量探针自己能记住多少）。
探针族至少两档：线性（kernel 的 `mc_linear_*`）和一个小非线性（`references/nonlinear_probe.md` 的集合注意力探针）。非线性探针更容易“自己学会”，必须看选择性。

## 第 3 步：先过拟合小样本
用 50–100 个训练样本把训练集交叉熵压到接近 0。压不下去 = 输入或标签有 bug，或探针太弱，先修，不要看留出结果。

## 第 4 步：三个数
1. **条件可用信息** ΔI = CE(B) − CE(B+X)，按聚类 bootstrap 给 95% 区间（`cond_info_ci`）。>0 说明 X 有比 B 多的可用信息。
2. **内容特异性** CE(B+别处X) − CE(B+X) > 0：信息来自本单元内容，不是通用增益或位置。
3. **选择性**：真实任务的增益减去打乱标签任务的增益。
另画**学习曲线 / 在线编码长度**（`learning_curve`、`online_codelength`）：训练样本 100 / 300 / 1,000 /…时 ΔI 是否还在涨；在线编码长度越短，说明越容易学。

## 第 5 步：判定
| 结果 | 结论 | 下一步 |
|---|---|---|
| ΔI>0、内容对照与打乱标签都过，曲线已平 | 信息在、数据量够 | 小规模真训练（原模型内）验证能否用上 |
| ΔI>0 且对照过，曲线还在涨 | 信息在，数据可能不够 | 按曲线外推所需数据量，决定是否扩数据 |
| 只 X > 空输入，但 B+X ≈ B | X 有信息但被 B 覆盖 | 不值得为 X 单独训练 |
| 非线性有、线性没有 | 信息存在但需要非线性读出 | 训练的读出部分要有足够容量 |
| 都 ≈ 对照 | 在该位置、该探针族下读不出 | 只是弱的“没有”证据：换层/换位置再测一次，再决定放弃 |

## 注意
- 探针是相关性的：读得出 ≠ 模型会用。通过后必须做一次小规模真训练。
- 负结果是弱证据，只说明在所选位置、所选探针族下读不出。
- 防泄漏：问题文字和选项本身就能给先验，所以“空输入”要包含问题文字那一档。
- 报告先写增益和区间，再写一句对方法的意义；不设任意幅度线。

## 文件
- `kernel.py`：`mc_linear_fit`、`mc_linear_ce`、`heldout_ce`、`cond_info_ci`、`online_codelength`、`learning_curve`、`shuffle_labels`。
- `references/config_template.md`：项目配置模板；`references/example.md`：已填示例（虚构项目）。
- `references/nonlinear_probe.md`：集合注意力探针（PyTorch）模板与训练设置。
- `references/literature.md`：方法出处与要点。
