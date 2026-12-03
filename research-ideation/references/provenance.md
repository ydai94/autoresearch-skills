# Method sources (checked 2026-10-24). Not needed to run the skill; read when revising it or when the user asks.
# The step each source shaped is listed at the end.

- Google Co-Scientist: generation / reflection / pairwise ranking / proximity de-dup / evolution / meta-review.
- AI Scientist v1/v2 (Sakana): literature search inside the ideation loop, up to ~10 rounds of novelty queries per idea; v2 starts from abstract-level ideas, not code edits.
- SciMON (Wang et al.): retrieve inspirations, then iteratively push the idea away from its nearest retrieved neighbours.
- ARIS (wanshuiyin/Auto-claude-code-research-in-sleep) idea-creator / novelty-check: landscape survey before brainstorming; structural-gap lenses; merge never drops "weak" ideas; novelty is annotated, not used to kill early; calibrated verdict rules; anti-packaging rule; "if the top picks are all safe, name the high-upside one".
- Alberto-Zhu/research-ideation: evidence ledger + search log; freeze 2–3 ordinary solutions BEFORE generation; mechanism argument form; "could more compute/data/tuning explain the gain?"
- Microsoft ResearchStudio-Idea / IdeaSpark (arXiv 2607.04439): 15 ideation patterns mined from 1,947 ICLR/ICML/NeurIPS papers incl. rejects; claim-level prior-art collision check (Scoop-Check); reject-favoured pattern combinations used as audit risk, not as bans.
- Si et al. 2025 (LLM ideas lack diversity, over-generate), Si et al. 2506.20803 (ideas degrade after execution → cheap pilot each), Trehan & Chopra 2601.03315 (LLMs default to training-data-popular choices; over-claim success).
- Karpathy autoresearch (2026) is for AFTER a direction is chosen (locked eval, one editable file, keep/revert, log every attempt) — not part of this skill.

Mapping to steps: landscape + ordinary solutions (Step 1) ← ARIS, Alberto-Zhu; split pool + lenses (Step 3) ← ARIS gaps,
IdeaSpark patterns, SciMON inspirations; collision check + verdict rules (Step 4b) ← AI Scientist v2, IdeaSpark Scoop-Check,
ARIS novelty-check; novelty boost (4c) ← SciMON; pairwise tournament + evolve (Steps 5–6) ← Co-Scientist; cheap pilot per
idea (Step 7) ← Si et al. 2506.20803.

# Added 2026-10-26 (literature sources, paper quality, feasibility gate)
- arXiv API terms: ≤ 1 request / 3 s, one connection at a time → host-wide lock in scripts/paper_search.py. Hugging Face paper
  search (huggingface.co/api/papers/search) tested 2026-10-26: no key, ~120 hits/query with abstract, upvotes, GitHub repo/stars.
  OpenReview api2 notes/search gives venue/decision strings (incl. DBLP records); per-forum review fetch needs a browser challenge
  (403), so review scores are not used. Semantic Scholar keyless search returned 429; key = 1 req/s.
  2026-10-26 key test: fake key → 403, real key accepted on search, bulk search (venue/year/sort filters), batch, citations
  (with citation contexts), references; ~50 % of keyed calls still 429 at 1–15 s spacing (AWS gateway TooManyRequestsException,
  cause unknown, not our pace) → 8 retries with 2–60 s backoff; 8 logical calls = 25 attempts, 0 failures.
- Ideation Arena (2608.29696) filters seed papers by ≥ 10 citations; HindSight (2603.15164) scores by citations + venue — both only
  work for older papers, hence venue status + claim audit for recent ones (quality_tiers.md).
- DeepScientist (ICLR 2026; 2509.26603): >5,000 ideas → ~1,100 tested → 21 progress findings; failures 60% implementation, 40% no gain
  → cheap pre-pilot filtering is the bottleneck (Step 6b).
- The Agentic Researcher guide (2603.15914): LLM derivations contain plausible errors; enforcing numerical verification against
  brute force on small instances improved results → gate item 3.
- ARIS formula-derivation / proof-checker (counterexample red team) / kill-argument → gate items 3 and 6 (ARIS uses a cross-model
  reviewer; here same-model, stated in the report).
- POPPER (ICML 2025; 2502.09858): falsification tests on measurable implications using existing data → gate items 2 and 4.
- SAGE / multi-hypothesis failure attribution (2606.31478): route a failure to hypothesis / design / implementation → failed-pilot rule.
- Open-ended AI research case studies (2607.27191): agents rejected hypotheses on underpowered experiments → gate item 5 (power).

# Added 2026-10-26 (second revision: patch-only output; free track, levels, portfolio)
- Wonder Pill (github.com/ara-mkr/Wonder-Pill, MIT, a Claude skill): never invent a what-if freely, derive it by inverting a
  named assumption; follow-ons along scale/time/reversal/audience/material/sense/causality; kill only for non-generativity,
  never for implausibility; tethered vs feral tags; gut-check line; "if everything seems sensible, it collapsed to the
  centre". Paraphrased into references/free_track.md (no text copied).
- IDEAgent (arXiv 2607.22375; github.com/declare-lab/IDEAgent): ideation as quality-diversity search; sequential memory with
  explicit comparison against earlier, historical and rejected ideas → free agent 2 sees agent 1's handles; per-level brackets.
- TasteGap, "Measuring the Gap Between Human and LLM Research Ideas" (arXiv 2607.01233): LLM ideas concentrate on bridge
  motivations and synthesis methods; humans more often replace, decouple, formalise; the gap persists with richer context
  and worsens with longer reasoning → research-move labels, ≤ 1 synthesis idea per agent.
- Deng, Brucks, Toubia (arXiv 2602.20408): LLM idea diversity is limited by fixation and by knowledge aggregation; reasoning
  prompts reduce fixation, ordinary personas (not "creative geniuses") partition knowledge; both together beat humans →
  everyday personas in the free track.
- Verbalized Sampling (arXiv 2510.01171): asking for a distribution with probabilities and sampling the tail recovers
  diversity lost to mode collapse → "list 8–10 with probabilities, develop the < 15% ones".
- Idea-Catalyst (arXiv 2603.12226): unconstrained cross-domain search stays inside the home field (normalised entropy 0.33)
  → cross-field inspiration searched in the other field's vocabulary.
- LLM Jaggedness (arXiv 2605.10574): different models succeed on different creative questions; sequential multi-model
  brainstorming helps → optional second model for free agent 2.
- Considered, not adopted: IdeaForge (adversarial critic-proposer-judge to "publication quality" — pushes toward the
  centre), LLM council skill (needs external API keys), cc-tree (tree exploration with evidence per node; overlaps Step 4).
- ResearchStudio-Idea / IdeaSpark (arXiv 2607.04439; github.com/microsoft/ResearchStudio), adopted 2026-11-13 at the user's
  request ("都加吧"): (a) simplest-version comparison built independently by a fresh agent, with the three honest branches
  and the observation premise (design-notes "Why the naive-baseline audit exists", T5) → F4b (4); (b) step-by-step run on a
  tiny instance, likely-fatal step first, try to break every guarantee (coherence_trace.txt) → F4b (5); (c) kill-switch
  integrity, byte-identical falsification + budget → scripts/freeze_first_test.py; (d) retry only on information gain, no
  in-place repair of a killed mechanism (0/3 survived in their tests) → F-1 requirements; (e) method-lineage tree with
  superseded fixes and inherited assumptions → module L. Their design notes report that the corpus-pattern audit checks
  decided no verdict and every abandon rested on an executed trace. Not adopted: the 15 conference-outcome patterns as
  generation guidance or acceptance priors (user: judging ideas by review outcome is odd; also their own finding that
  generation-side constraints pull candidates toward frequent corpus moves), one-idea-per-run pipeline, LLM-judge
  listwise evaluation (no implementation outcomes; our metric is pilot yield).

## Revision 9 (2026-11-22) sources
- Ueda et al., Exploring Design of Multi-Agent LLM Dialogues for Research Ideation, SIGDIAL 2025 (arXiv 2507.08350):
  more agents, deeper interaction, more heterogeneous personas -> more diverse ideas; more critics -> lower quality.
- Lu et al., LLM Discussion, COLM 2024 (arXiv 2405.06373): multi-round build-on exchange with roles beats single agent,
  brainstorm-then-select and debate on originality (creativity tests, not research ideas).
- Diversity collapse in multi-agent LLM systems (arXiv 2604.18005): interaction structure, leader-led groups shrink
  diversity; The Cost of Consensus (arXiv 2605.00914): conformity at minimal peer exposure.
- Jiang et al., Artificial Hivemind, NeurIPS 2025 (arXiv 2510.22954): intra- and inter-model homogeneity; contested by
  Schaeffer et al. (arXiv 2609.33936): prompting raises measured diversity.
- QDAIF (Bradley et al., ICLR 2024, arXiv 2310.13032): archive of diverse solutions, generate into empty cells.
- Skills read 2026-11-22 (GitHub): OpenLAIR/dr-claw inno-idea-generation (later rounds list all earlier candidates,
  new family); ResearAI/DeepScientist idea (re-widen with new lenses if homogeneous); PKU-DAIR/AutoSci ideate
  (anti-repetition memory); simota/agent-skills spark (single-source ideas never auto-deprioritised);
  thongdt89/scientific-brainstorming (scale shifting; user does half the talking); qf-studio/navigator nav-triz
  (separation in time / space / condition / level); corygabrielsen/skills brainstorm (diversity axes incl. elimination).
