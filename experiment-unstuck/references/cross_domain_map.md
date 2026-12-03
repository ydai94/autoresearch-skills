# 难点 → 相关领域对照表

用法：先把难点写成领域无关的一句话（第 4 步），再在下面找形状相近的条目，取 3–5 个领域，用各领域自己的术语去检索。表格只是起点，遇到不在表里的难点就自己类比。

| 难点形状 | 可借鉴的领域 | 用于检索的术语示例 |
|---|---|---|
| 预算受限下决定保留什么，未来查询未知 | 缓存替换与在线算法；流式算法；数据库；神经科学记忆巩固 | cache replacement policy, competitive analysis paging, reservoir sampling, count-min sketch, coreset streaming, buffer pool management, hippocampal replay consolidation |
| 压缩后细节丢失（合并让表示变"泛"） | 信息论与率失真；压缩感知；信号处理；推荐系统中的多兴趣表示 | rate-distortion, sparse coding dictionary, compressed sensing recovery, residual vector quantization, product quantization, multi-interest embedding |
| 从大量候选中找少数相关证据（检索/选择） | 信息检索；推荐召回；目标检测的候选生成；主动视觉 | two-stage retrieval reranking, learned sparse retrieval, candidate generation, region proposal, saccade active sensing |
| 旧信息被新信息修正/覆盖（更新、冲突） | 数据库与版本控制；知识库维护；贝叶斯滤波；认知科学的记忆再巩固 | temporal database bitemporal, event sourcing, belief revision AGM, Kalman filter update, reconsolidation |
| 持续学习中的遗忘与干扰 | 持续学习；控制论；神经科学 | elastic weight consolidation, complementary learning systems, synaptic consolidation, replay buffer |
| 训练信号稀疏、延迟、与最终指标不一致 | 强化学习；结构化预测；运筹优化 | credit assignment, reward shaping, surrogate loss, learning to rank, straight-through estimator, REINFORCE variance reduction |
| 测试时自适应不稳定或无效 | 自适应控制；元学习；在线凸优化；信号处理自适应滤波 | adaptive filter LMS RLS, meta-learning inner loop, online mirror descent, test-time adaptation entropy |
| 多个组件/槽位塌缩成相同表示 | 聚类；混合专家；对称性破缺；对比学习 | slot attention symmetry breaking, MoE load balancing, k-means dead centroids, contrastive uniformity |
| 长序列/长上下文中位置与时间信息混乱 | 信号处理；时间序列；语音 | positional interpolation, time encoding, temporal point process, segment-level recurrence |
| 分布外 / 不同数据集表现差异大 | 因果推断；领域自适应；统计学 | covariate shift, invariant risk minimization, importance weighting, stratified evaluation |
| 指标涨不动，疑似上限 | 统计学习理论；信息论 | oracle upper bound, Bayes error estimation, information bottleneck, capacity scaling law |

检索提示：
- 每个领域先找综述或经典教材章节理解机制，再找 1–2 篇最近的、和深度学习结合的工作。
- 记下机制成立的前提（如缓存理论假设请求分布平稳、压缩感知假设稀疏），迁移前逐条核对。
