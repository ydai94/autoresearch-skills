# 方法出处

- Hewitt & Liang 2019（EMNLP），Designing and Interpreting Probes with Control Tasks：探针准确率混淆了“表示编码了什么”和“探针自己学会了什么”；用打乱标签的对照任务，选择性 = 真实任务 − 对照任务；线性探针选择性高，非线性低。
- Xu et al. 2020（ICLR），A Theory of Usable Information under Computational Constraints：V-可用信息 I_V(X→Y) = H_V(Y) − H_V(Y|X)，用给定模型族能达到的最小交叉熵定义。
- Hewitt, Ethayarajh, Liang, Manning 2021（EMNLP），Conditional probing：估计 I_V(表示→性质 | 基线)，即比基线多出来的可用信息。
- Voita & Titov 2020（EMNLP），Information-Theoretic Probing with MDL：在线编码长度衡量“要多少数据、学得多快”，不需要为选择性调超参。
- Ethayarajh et al. 2022（ICML），V-usable information 与逐样本 PVI：可看哪些题的信息量大。
- Belinkov 2022（Computational Linguistics），Probing Classifiers 综述：探针结果只有相对声明的对照才有意义；负结果是弱证据；探针是相关性的，不证明因果作用。
