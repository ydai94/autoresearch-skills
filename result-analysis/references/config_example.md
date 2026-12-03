# 配置例子（虚构项目，仅示意结构）：大仓库代码补全

- PROJECT: repo_completion（代码补全，7B 代码模型，自建 2,400 个目标函数）
- RECORDS: <records_dir>/（DESIGN.md、SYNTHESIS.md、ledger.csv、RUNNING.md、reports/）
- RESULT_FORMAT: results/<exp>/p*.jsonl；kind='q' 行含 uid、repo、answer、res={条件: 是否通过单元测试 / 各候选 log-prob}
- QSET: data/qsets/full_set.json（2,400 题 / 120 个仓库）；cross_file.json（依赖定义在别的文件）
- CLUSTER: repo
- CONDITIONS: 每个实验的报告里写明；常见角色——基线 "BM25 top-4"；内容对照 "别的仓库的同名文件"；参照 "oracle 依赖定义"
- METADATA: 依赖定义个数、是否跨文件、目标函数长度
- CONTENT_SOURCE: 静态分析得到的调用图 data/callgraph/<repo>.json
- TOOLS: scripts/evalkit.py（Run(path, qset).diff / gain，按仓库 bootstrap，未完成不报）
- ACCESS: 集群上只读分析，不改共享记录文件
