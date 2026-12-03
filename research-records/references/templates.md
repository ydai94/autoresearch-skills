# Templates

## 单个实验报告 `<实验目录>/reports/NN_YYYY-MM-DD_<slug>.md`（只写结果，写完冻结）
```
## <做了什么，一句话>（<脚本>，<results 目录>，<日期>）
假设：<一句话>。检查的组件：<方法的哪一部分 / 哪个前提>。prior check：<SYNTHESIS / 台账里相关的 id>。
预注册：<kill 标准>。
设置：<模型、数据、题数（是否全集）、条件、对照（自己 vs 别的视频）>。作业号：<…>。
结果：<数字 + CI，逐条>。
判定：<按预注册：通过 / 否定>。
局限：<样本、子集、已知问题>。
```
更正只能追加在末尾：
```
## 更正（YYYY-MM-DD）
<哪一句错了、正确的是什么、依据（文件 / 作业号）>。
```

## 台账 `experiments/ledger.csv`（每个实验一行，用 csv 模块读写）
```
id,date,folder,report_file,title,tests,benchmark,n,full_set,main_result,control_other,verdict,notes,source,gpu_hours,frozen_md5
```
- full_set：yes / no / na（不是问答评测）。
- control_other：yes / no / na（有没有"自己 vs 别的样本内容"对照）。
- verdict：kept（当前方法在用）/ killed（预注册否定或明确停止）/ negative / positive（有收益但不在当前方法里）/ diagnostic / infra / superseded。
- source：这个实验从哪来：`ideation 第 N 轮（想法名）` / `用户提出（…）` / `后续追问（台账 id）` / `复查建议（experiment-unstuck）`。回顾 ideation 成功率时按这一列筛。
- gpu_hours：报告里列出的作业的 GPU 时数之和（sacct：Elapsed × GPU 数）；写成"≥ X（n 个作业）"表示报告没有列全作业号；没有 GPU 填 0。
- frozen_md5：由 `check_records.py --freeze` 填，之后不要手改。
- 可选列（追加在 frozen_md5 之后，`check_loop.py` 用）：`direction`（方向短名，沿用已有名字）、`level`（1 组件 / 2 结构 / 3 重设问题 / 4 现象）、`bar_met`（yes / no / unclear，按预注册标准；诊断和基础设施实验留空）。说明见 loop_guard.md 第 3 节。

## STATE.md（交接文件，≤ 4 KB）
模板见 references/loop_guard.md 第 1 节。

## SYNTHESIS.md（≤ 16 KB，只放当前成立的结论）
```
# <项目> 总图（截至 YYYY-MM-DD）
<一段话：出处写法；与 DESIGN.md 的关系>
## 1. <主题>
1. <结论一两句，带关键数字>。（<台账 id>）
```

## closed.md（已关闭的方向，每个方向一段）
```
## <方向>（关闭于 YYYY-MM-DD）
试了什么：<…>。为什么停：<数字 + 规则>。出处：<台账 id 列表>。重开条件：<什么新证据会让它值得再试>。
```

## superseded.md（被推翻的结论，每条一行）
```
- YYYY-MM-DD｜旧结论：<…>（原出处）→ 被 <台账 id> 推翻：<新结论>。
```

## INDEX.md（每个实验目录一行）
```
| 实验目录 | 问了什么 | 时间 | 模型 | 状态 | 报告位置 |
```

## RUNNING.md（正在进行的工作，每个会话开工加一行、结束标"完成"）
```
| 开始 | 会话 | 在做什么 | 会改的文件 | 作业号 | 状态 |
|---|---|---|---|---|---|
| 2026-10-25 22:40 | 记录整理 | 迁移报告、建台账 | SYNTHESIS.md, ledger.csv | — | 完成 |
```
