# 集合注意力探针（非线性档，PyTorch）

```python
import torch, torch.nn as nn
class SetProbe(nn.Module):
    """query: (B, n_opt, d) option/question vectors; mem: (B, M, d) memory tokens; mask: (B, M) bool."""
    def __init__(self, d, h=256, heads=4):
        super().__init__()
        self.q = nn.Linear(d, h); self.kv = nn.Linear(d, h)
        self.att = nn.MultiheadAttention(h, heads, batch_first=True)
        self.out = nn.Sequential(nn.Linear(2 * h, h), nn.GELU(), nn.Linear(h, 1))
    def forward(self, query, mem, mask=None):
        q = self.q(query); kv = self.kv(mem)
        r, _ = self.att(q, kv, kv, key_padding_mask=None if mask is None else ~mask)
        return self.out(torch.cat([q, r], -1)).squeeze(-1)   # (B, n_opt) option logits
```

训练设置（所有条件相同、事先固定）：AdamW lr 1e-3、weight decay 0.01、batch 32、最多 50 轮、按留出集交叉熵早停（耐心 5）、3 个种子取均值。
条件“只 B”“B+X”“B+别处 X”只换 mem 的内容，探针结构与超参不变；“空输入”给 mem 一个全零 token。
先在 50–100 个样本上过拟合（训练交叉熵 < 0.05）。字节对齐：B+X 的 token 总字节与“同字节全给 B”相同。
