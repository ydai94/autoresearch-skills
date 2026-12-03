# Paper quality tiers (Steps 1, 3, 4b, 5). Citation counts are useless for papers < ~9 months old; do not filter on them.

## Where tiers apply — and where they do NOT
- APPLY to: landscape.md claims of the form "mechanism X works" (cite tier A/B evidence, or mark "tier C only");
  the inspiration papers handed to generators (prefer A/B); the "why it could beat {STRONG_BASELINE}" argument of an idea.
- DO NOT apply to the collision check (Step 4b). A weak or rejected preprint still scoops novelty — a reviewer will cite it.
  Checkers search and report all tiers; the tier is shown next to the closest paper only as context.

## Tiers (metadata part is automatic: paper_search.annotate_venues -> auto_tier)
- A — accepted at a peer-reviewed venue (OpenReview decision or DBLP record of a conference/journal; workshop papers are B).
- B — not (yet) accepted, but has public code (GitHub repo) or a workshop acceptance, AND passes the claim audit below.
- C — everything else, including any paper that fails the claim audit. Rejected-then-unrevised papers are C unless the audit passes.
`auto_tier` 'A?' = no OpenReview/DBLP match but Semantic Scholar names a non-arXiv venue (check it is the main track,
not a workshop or findings, before treating it as A). 'B?' / 'C?' means "decide after the claim audit". Rejection at one venue is weak evidence; read the audit, not the label.
HF upvotes and GitHub stars are popularity, not correctness: use them only to break ties when choosing what to read.

## Claim audit (read the experiments section; ~5 min per paper; only for papers used as evidence or inspiration)
1. Same base model for method and baselines?  2. Same budget (tokens / memory / compute) at comparison?
3. Standard benchmark + the field's standard baselines (from landscape.md), not only self-made ones?
4. Ablation isolating the claimed component?  5. Variance reported (seeds, CIs) or effect large vs. benchmark noise?
6. Could more compute/data/tuning alone explain the gain?
Record pass/fail per item in the source table (`audit` column). >= 2 fails -> C, and the paper's gain is "unverified" in the landscape.
