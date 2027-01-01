# 从读者的问题反推改法

以下是虚构的写作练习。数字只用于演示如何解释结果，不代表已发表的研究。

## “这两个实验有什么区别？”

假设第一项实验同时更换了检索器并增加了文档数量。读者需要知道下一项对照能排除什么解释。

> The new system answers more questions correctly, but it also retrieves twice as many passages. To isolate the effect of the retriever, we compare both systems with five passages per question.

若等量对照后差距消失，结论限于这个条件。还不能断言多取文档完全解释了最初的提升。

## “两边的失败里都占一半，怎么就更常见了？”

> Both systems cite the wrong document in half of their failed answers. However, System A fails on 40 of the 200 questions and System B on only 20. A citation error therefore affects 10% of all answers from A and 5% from B.

先核对分母。两组各答 200 题，引用错误分别有 20 和 10 次。若两类错误可能重叠，还需要区分错误次数和受影响的回答数。

## “模型数、类别数和标注总数怎么算？”

> We focus on dates and names because both account for frequent errors in the summaries. For each category, we sample 30 summaries across three systems. Four annotators independently review the same 60 summaries.

两类各 30 篇，三个系统是样本来源。每人看同一批，共 240 条评分记录。判断一致率前还要说明分母是每条评分还是每篇摘要的多数票。

## “Discussion 比 Results 多说了什么？”

假设方法 A 答对 90 题，其中 60 题的引用也支持答案。方法 B 答对 80 题，其中 75 题有支持证据。两者回答相同的 100 题。

> Requiring supporting evidence reverses the ranking of the two systems. System A answers more questions correctly, but System B gives more correct answers with a supporting citation. For readers who need to verify an answer, the second measure better reflects the usefulness of the system.

段首提出判断，随后解释比较，段末说明对哪种使用场景有意义。结论再回到整篇论文的研究问题。
