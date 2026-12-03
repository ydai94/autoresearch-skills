# Collision-check rules (Step 3b) — paraphrased from ARIS novelty-check and Alberto-Zhu/research-ideation

Search widely; judge calibrated. Both errors are costly: passing an idea a paper already contains, and killing a viable idea
because the area has neighbours.
1. Nearby work is information for the report, not a verdict.
2. "Published" requires a specific named paper that already contains the same mechanism and claim. No named paper → not published.
3. Crowded but with a clear delta → keep; write the delta as one sentence a reviewer could verify.
4. Thin delta → keep, flagged; say what would make the delta carry (input to Step 3c), not why it should die. If you cannot
   name what makes it thin, it is not thin.
5. Concurrent/competing work is a race, not a veto — report it to the user.
6. A direct attack on a central problem is novel if nobody has executed it well; "hot area" ≠ "taken".
7. Mark abstract-only reads. Mechanism-level overlap claims need method-section evidence when available.
8. Failed retrieval is not evidence of absence; record the queries.
9. This is an early gate; pilots and review come later. When torn, choose the more permissive verdict.
10. Combining known parts is not a collision (user, 2026-11-01: "好多都是东抄一块西抄一块，比如 vit 说白了也就是 transformer").
   A known operator moved to a new input, setting or failure is judged by what it enables there (a new claim, a new result,
   a failure it fixes), not by whether each part exists. Only rule 2 removes an idea; a thin delta is never a reason for the
   lead to drop an idea at ranking or presentation time (run 13 dropped three thin families this way — wrong).

## Lineage (module L only, on the picked card; added 2026-11-13, from IdeaSpark Phase 1, arXiv 2607.04439)
Arrange the picked card's retrieved neighbours as a tree: each method linked to the earlier method it refines or replaces,
from foundational ancestors to current leaves. Older ancestors the search window missed may be added from memory only as
awareness nodes, marked non-citable (they carry no novelty claim). Read three things off the tree: (1) a fix an ancestor
already implemented is superseded, not new — say which ancestor; (2) the assumption every leaf inherits from a shared
ancestor, but only if the retrieved methods actually show it — record it for the next run's ASSUMPTIONS list; (3) the
unmet need no leaf reaches. Do not pad a young line with invented ancestors. The tree is information for the report; only
rule 2 removes an idea.
