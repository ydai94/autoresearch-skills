import numpy as np
import pandas as pd

def correctness(rows, conds, answer_key="answer", res_key="res", letters="ABCDEFGH"):
    """rows: list of dicts with res={cond: [score per option]}. Adds pred_/correct_/margin_/p_true_ columns per condition."""
    out = []
    for r in rows:
        d = {k: v for k, v in r.items() if k != res_key}
        t = letters.index(r[answer_key])
        for c in conds:
            s = np.asarray(r[res_key][c], float)
            p = np.exp(s - s.max())
            p = p / p.sum()
            o = np.sort(p)[::-1]
            d["pred_" + c] = letters[int(s.argmax())]
            d["correct_" + c] = int(s.argmax() == t)
            d["margin_" + c] = float(o[0] - o[1])
            d["p_true_" + c] = float(p[t])
        out.append(d)
    return pd.DataFrame(out)

def cluster_boot(x, clusters, n_boot=2000, seed=0):
    """Mean of x and a percentile CI from resampling clusters with replacement. Returns (mean, lo, hi, se)."""
    x = np.asarray(x, float)
    cl = np.asarray(clusters)
    u = np.unique(cl)
    idx = [np.where(cl == v)[0] for v in u]
    rng = np.random.default_rng(seed)
    bs = np.array([x[np.concatenate([idx[i] for i in rng.integers(0, len(u), len(u))])].mean() for _ in range(n_boot)])
    return float(x.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), float(bs.std())

def paired_table(df, a, b, cluster="video"):
    """Four-cell table of A vs B, paired diff with cluster CI, exact McNemar p, share of B-correct kept, MDE at 80% power."""
    from scipy.stats import binomtest
    ca, cb = df["correct_" + a], df["correct_" + b]
    both = int(((ca == 1) & (cb == 1)).sum())
    a_only = int(((ca == 1) & (cb == 0)).sum())
    b_only = int(((ca == 0) & (cb == 1)).sum())
    neither = int(((ca == 0) & (cb == 0)).sum())
    m, lo, hi, se = cluster_boot(ca - cb, df[cluster])
    p = binomtest(a_only, a_only + b_only, 0.5).pvalue if a_only + b_only else 1.0
    return dict(a=a, b=b, both=both, a_only=a_only, b_only=b_only, neither=neither, diff=m, ci=(lo, hi), se=se,
                kept_b_correct=both / max(1, both + b_only), mcnemar_p=float(p), mde80=2.8 * se)

def flip_sets(df, method, base, id_col="uid"):
    """Sets of ids gained (base wrong, method right) and lost (base right, method wrong)."""
    g = set(df.loc[(df["correct_" + method] == 1) & (df["correct_" + base] == 0), id_col])
    l = set(df.loc[(df["correct_" + method] == 0) & (df["correct_" + base] == 1), id_col])
    return g, l

def churn_vs_control(df, own, other, base, id_col="uid"):
    """Flips from own content vs flips from a content control, their overlap, and net gain in excess of the control."""
    go, lo = flip_sets(df, own, base, id_col)
    gc, lc = flip_sets(df, other, base, id_col)
    return dict(own_gain=len(go), own_loss=len(lo), ctrl_gain=len(gc), ctrl_loss=len(lc),
                gain_overlap=len(go & gc), loss_overlap=len(lo & lc), own_gain_only=len(go - gc),
                excess_net=(len(go) - len(lo)) - (len(gc) - len(lc)))

def stratify(df, a, b, by, cluster="video", min_n=30):
    """Paired diff A-B per stratum with cluster CI; strata smaller than min_n are flagged as small."""
    rows = []
    for k, g in df.groupby(by, observed=True):
        m, lo, hi, se = cluster_boot(g["correct_" + a] - g["correct_" + b], g[cluster])
        rows.append(dict(stratum=k, n=len(g), n_clusters=g[cluster].nunique(), acc_b=float(g["correct_" + b].mean()),
                         acc_a=float(g["correct_" + a].mean()), diff=m, lo=lo, hi=hi, small=len(g) < min_n))
    return pd.DataFrame(rows)

def letter_bias(df, conds, answer_key="answer"):
    """Share of each predicted letter per condition next to the answer distribution."""
    t = {"answers": df[answer_key].value_counts(normalize=True)}
    for c in conds:
        t[c] = df["pred_" + c].value_counts(normalize=True)
    return pd.DataFrame(t).fillna(0).round(3)
