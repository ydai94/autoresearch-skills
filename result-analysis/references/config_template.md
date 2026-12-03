# 项目配置模板（复制后填写）

- PROJECT: 项目名
- RECORDS: 记录目录（DESIGN / SYNTHESIS / ledger / RUNNING 所在处）
- RESULT_FORMAT: 结果文件路径模式与每行字段（题 id、聚类单元、答案、各条件的选项分数）
- QSET: 完整题集文件；只在完整题集上报差值
- CLUSTER: 聚类单元字段（bootstrap 按它重采样）
- CONDITIONS: 条件名 → 角色（方法 / 基线 / 内容对照 / 上界参照 / 下界参照）
- METADATA: 可用于分层的字段（题型、证据位置、长度、类型）及其来源文件
- CONTENT_SOURCE: 组件实际提供的内容在哪里（用于读样例）
- TOOLS: 项目已有的分析库（主数字以它为准）
- ACCESS: 数据在哪台机器、怎么读、哪些文件不能改
