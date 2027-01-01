---
name: research-records
description: "项目实验记录的组织规范与维护流程：每个实验一个冻结的报告文件、一张结构化台账（ledger.csv）、有上限的 SYNTHESIS（只放当前结论）、closed.md（已关闭方向）、superseded.md（被推翻的结论）、INDEX.md 与 DESIGN.md；附拆分大 REPORT 和检查记录的脚本。解决单个 REPORT 越写越长、上下文过多、agent 反复改旧内容的问题。Use when starting records for a new project, when a REPORT/SYNTHESIS has grown too long, before writing up a finished experiment, when correcting or overturning a result, when closing a research direction, at the start of a session to know what to read, or when the work is going in circles (handoff file STATE.md + scripts/check_loop.py). Triggers: 整理报告, 转圈, 绕回来了, 这个做过了, 新开会话, report 太长, 记录怎么组织, 写实验结果, 更新 synthesis, 结论被推翻, 这个方向停了, migrate REPORT.md."
---

# Research records：实验记录规范

## 为什么
一个不断追加的 REPORT.md 会失控：另一个项目到 Exp 275 时 REPORT 有 1.07 MB、SYNTHESIS 388 KB。agent 读不完，只能读一部分；读进旧内容又会顺手"改进"它，或者因为新结果和旧结论对不上就改旧结论，于是来回改。原因是"所有内容放在一个可随便编辑的大文件里"。本规范把记录分成**冻结的原始结果**和**有上限、可重写的当前认识**两层。

## 文件结构（项目的 experiments/ 目录下）
| 文件 | 内容 | 能不能改 | 上限 |
|---|---|---|---|
| `DESIGN.md` | 硬约束、证据链、当前方法、评判规则、未定事项 | 可改，注明日期和依据 | 12 KB |
| `SYNTHESIS.md` | **当前成立**的结论，每条一两句 + 台账 id | 唯一可整段重写的结论文件 | 16 KB |
| `ledger.csv` | 每个实验一行（字段见 references/templates.md） | 只追加行；改 verdict / notes 要在 notes 写日期 | 不限，用代码查 |
| `STATE.md` | 交接文件：目标、当前假设、最近 3 次尝试、封锁清单、下一步（模板见 references/loop_guard.md） | 每轮结束整份重写 | 4 KB |
| `INDEX.md` | 每个实验目录一行 | 可改 | 8 KB |
| `RUNNING.md` | 正在进行的工作：每个写入会话一行（开始时间、在做什么、会改哪些文件、作业号、状态） | 开工加一行，结束标"完成" | — |
| `closed.md` | 已关闭的方向：试了什么、为什么停、重开条件 | 只追加 | 不限，开工不读 |
| `superseded.md` | 被推翻的结论：旧 → 新，各带出处 | 只追加 | 不限，开工不读 |
| `<实验目录>/reports/NN_YYYY-MM-DD_<slug>.md` | 一个实验的结果原文（设计、作业号、数字、局限） | **写完冻结**，只能在末尾追加 `## 更正（日期）` | 单个文件建议 ≤ 4 KB |
| `<实验目录>/REPORT.md` | 该目录报告的目录页（指向 reports/），或小实验的唯一报告 | 目录页可改 | — |
| `prompts/` | 项目里用过的每一条模型提示词（判官、自然度 / 清晰度打分、写指令 / 写问题、看图标注、编码器模板等）：每条一个 `<实验id>_<用途>.md`，原文照抄（system、user 模板、工具 / JSON 格式），表头写用途、实验、使用模型、调用参数（温度、图片尺寸、每次几张）、输入字段、输出格式、结果文件、已知可靠性、来源；另有 `PROMPTS.csv` 索引和 `README.md`。用途：以后换 API 或其他模型大批量重跑比对（用户 2026-11-06） | 只追加；措辞改了就另存新版本并在索引里标哪版出了最终结果 | — |

分析和解释只写进 SYNTHESIS / closed / superseded，不写进实验报告。

## 接手、提案和结果检查
已有标准台账时，按当前任务选一条命令（路径相对本 skill）。只读查看不登记会话，不改文件。独立盲审按其证据范围执行，跳过常规交接。
- 普通接手运行 `python3 scripts/status.py <experiments>`，看登记中的会话、最近三条实验、记录错误和封锁方向。再按下节核对原文。遇到作业号查实时调度状态，离线标未知。
- 提案时加 `--proposal proposal.md`，已包含下节的查重。先核对方向和层级是否填写正确。失败时先查原因，不能靠改名或空泛的“新证据”绕过检查。连续失败按原有阈值（连续三次）复查，转 experiment-unstuck。
- 有结果时加 `--ids expected.txt baseline.txt method.txt`。每行一个唯一 ID，无表头，预期清单来自实验设计。重复测量用样本和轮次的组合键。缺失、多余、重复或空 ID 先修复，再按 ID 对齐交给 result-analysis。已有等价校验可直接用。
- 命令只读，非零退出先处理对应问题。概览中的 BLOCK 只限制相关方向和层级。通过后仍需确认授权、资源预算和并发占用。只报告当前阻碍和一个下一步，保留提案所需的 prior check。

## 开工时读什么（固定顺序，不整份载入单个报告）
0. 先看 `RUNNING.md`，实际写入前给自己加一行。要改共享文件（DESIGN、SYNTHESIS、ledger、closed、superseded、INDEX）时，如果别的会话占着同一个文件，就等它标"完成"再改。结束时把自己那行标"完成"。
1. `STATE.md`（有就先读；新会话只靠它接上进度，不靠折叠摘要）→ `DESIGN.md` → `SYNTHESIS.md` → `INDEX.md`。
2. 台账：用代码筛选（`csv` 模块；按 tests / benchmark / verdict / 关键词），而不是通读。
3. 只在需要具体数字或设置时，打开台账指向的那一份报告。
4. `closed.md` / `superseded.md` 只在提议的方向可能已关闭、或结论可能被推翻时 grep。
提任何实验前写 prior check：列出相关台账 id 和它们的 verdict，并把 `python3 check_loop.py <experiments> --proposal proposal.md` 的输出原样贴上（FAIL 的处理见 references/loop_guard.md 第 4 节）。

## 写入流程
**新实验完成**
0. 数字用 evalkit（或等价的完整题集 + 对照检查）算出来，不手抄中间结果。
1. 按模板写 `reports/NN_日期_<slug>.md`（NN 接着该目录最大编号）。只写结果。
1b. 实验里调用了模型提示词（包括交给子 agent 的写题 / 标注规则），在跑的当时就写进 `prompts/`，并在报告里写出条目文件名；不要等事后从会话记录里找。
2. 台账追加一行；`full_set`、`control_other`、`source`（实验从哪来）必须如实填；有可选列时填 `direction`、`level`、`bar_met`（按预注册标准，不事后改标准）。报告里必须写全作业号。
3. 运行 `python3 gpu_hours.py <experiments> --write`（用 sacct 填 GPU 时数），再运行 `python3 check_records.py <experiments> --freeze` 记录冻结校验值。
4. 结论变了才改 SYNTHESIS：改对应那一行，不重写别的节。
5. 运行 `check_loop.py`；一轮（3–5 个实验）结束或出现 WARN / BLOCK 时重写 STATE.md，并按 loop_guard.md 第 2 节从干净上下文决定下一步。
**发现旧报告有错**：在那份报告末尾追加 `## 更正（日期）`，原文不动；台账 notes 写"见更正 日期"；受影响的 SYNTHESIS 条目同步改。
**结论被推翻**：SYNTHESIS 里用新结论替换旧的一行；旧结论连同推翻它的台账 id 追加到 `superseded.md`。
**方向关闭**：从 SYNTHESIS 删去该方向的条目，在 `closed.md` 追加一段（试了什么、为什么停、出处 id、重开条件）；台账相关行 verdict 改为 killed 并在 notes 写日期。
**SYNTHESIS 超过上限**：先把已关闭方向移到 closed.md、把已被推翻的移到 superseded.md；仍超限再合并同一主题的条目。不要删掉仍成立的负结果。

## 子 agent 跑实验时的核查分工（2026-11-04，用户：核查重复，费时费 token）
- 每个实验只核查一次数字，由主 agent 做：一次远程调用，从逐题结果重算 2–3 个主数字，一致就报告。
- 子 agent 不另外重算或复核数字：分析脚本打印汇总表，报告里的数字照抄脚本输出。冒烟阶段验证实验本身的检查（不改设置时逐位相同、恒等替换等）照常保留。
- 报告写短：设置、主表、对照、三档判定、限制。解读不写进报告，由主 agent 和用户讨论。
- GPU 作业一跑完，主 agent 就直接从结果文件算主结果告诉用户，不等子 agent 写完报告。
- 给子 agent 的任务说明里不要写"自己核对 3–5 个关键数字"。

## 迁移已有的大 REPORT
1. 备份：`cp REPORT.md reports/_legacy_REPORT_<日期>.md`（文件名以 `_` 开头，检查脚本忽略它）。
2. 拆分：`python3 scripts/split_report.py REPORT.md reports/ > manifest.tsv`（按 `## ` 小节拆，文件名带日期和 slug；不改原文件）。
3. 台账：逐份读拆出的文件填一行（文件多时交给子 agent，要求全读、数字逐字复制、用 csv 模块写）。
4. `REPORT.md` 改成目录页：一句说明 + 指向 reports/ 和 ledger.csv。
5. 旧 SYNTHESIS 拆成三份：当前结论 → SYNTHESIS（守上限），已关闭方向 → closed.md，被推翻的 → superseded.md；旧文件备份为 `SYNTHESIS_legacy_<日期>.md`。
6. 运行 `check_records.py --freeze`，确认没有 FAIL。
上传到远程服务器用带引号的 heredoc（`cat > f <<'EOF'`），不要用 base64 传文件内容。

## 脚本
- `scripts/split_report.py`：按 `## ` 小节拆分大报告，不改原文件。
- `scripts/gpu_hours.py`：从报告里的作业号查 sacct，填台账空着的 gpu_hours。
- `scripts/evalkit.py`：共用分析模块（多选题问答实验）。`Run(results_dir, qset)` 只在完整题集上报配对差值和按视频重采样的 CI，题不全时返回"未完成"；`gain()` 要求同时给出"自己 vs 别的内容"对照，否则标"未定"。题集存成 `data/qsets/<name>.json`。结果格式不同时改 `load()`。
- `scripts/check_loop.py`：只读。查转圈：全台账和每个方向的连续失败（方向连续 3 次未达标就封锁该层及以下）、最近实验是否集中在一个方向或全是组件层改动、新方案和 closed.md / 旧实验的相似度（同义词会压低分数，前 3 条要看）。用法和阈值标定见脚本开头。
- `scripts/check_records.py`：只读，`--freeze` 时只写台账的 frozen_md5 列。检查：受限文件的大小；台账表头；台账里的文件都存在、reports/ 下的文件都在台账里；冻结报告在更正段之前的正文没有被改；标为 kept / positive 却只用了部分题集或没有"自己 vs 别的内容"对照的行（警告）；RUNNING.md 里超过 24 小时还没标完成的行，以及被多个进行中会话同时占用的文件（警告）。

## 示例
示例项目（集群上的 `<project>/experiments/`，迁移到本布局时）：两份大 REPORT 拆成 68 份冻结报告，台账 75 行，脚本放在 `experiments/tools/`。迁移时注意：csv 写入要用 `lineterminator="\n"`，否则经 shell 传输后校验值对不上。

## 记忆维护（跨会话记忆不要变成第二份报告）
**写入规则**：实验结果、设计状态、计划一律写进文件（报告、台账、DESIGN、RUNNING.md），不写进记忆。记忆只放文件里没有的三类：用户的偏好和规则；服务器和工具的操作经验；文件在哪、先读哪个。写之前先问：这条在台账或 DESIGN 里有吗？有就不写。
**触发整理**：开工时用 `host.query("SELECT COUNT(*) FROM memories WHERE subject_project_id=... AND superseded_by IS NULL")` 看本项目记忆条数。超过上次整理后条数的 1.5 倍，或者距上次整理超过 4 周，就提议整理（不自动删）。
**整理流程**：
1. 全部导出存成 artifact 作为备份（id、日期、证据标签、正文）。
2. 交给子 agent 对照台账、SYNTHESIS、closed、superseded、DESIGN 逐条分为删 / 留 / 改写，每条写理由和覆盖它的台账 id；不允许它自己改记忆。
3. 主 agent 复核：用户说过的规则（stated）即使文件里有也保留，因为记忆会在每个会话自动出现；代码和操作上的坑保留。
4. 把清单（CSV）给用户确认，确认后才删除和改写；用户自己写的条目只能由用户在设置页改。
5. 在项目记忆里记下这次整理的日期和整理后的条数，作为下次触发的基准。

## 与其他 skill 的关系
- 转圈时的完整流程（交接文件、何时重来、转圈复查子 agent、升级顺序）：references/loop_guard.md。
- experiment-unstuck：盘点实验时先读台账，再按需打开报告；它和 research-ideation 都是升级顺序里的一步。
- research-ideation：配置里的 RECORDS 指向 SYNTHESIS + 台账；生成器的简报里不放这些（只给过滤和评审环节）。
