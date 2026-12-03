---
name: research-ideation
description: "Generate research ideas fast with sub-agents when the work is stuck, circling, repeating or producing small fixes, then test them. Error-first difficulty analysis; two generation rounds (adjacent-field, theory, in-field and structure-and-scale agents generate apart, then each sees the anonymous map of ideas so far and of earlier runs and goes elsewhere); optional user hunches as seeds; method cards with first test and kill criterion; record check; mandatory zero-GPU premise check on saved data; 4-6 cards plus an unfiltered material column (the most unusual module of every paper read, and recent home-field papers) as outside input for the user's intuition. Optional full run: literature check, tournament, feasibility gate. Use when the user asks for new ideas, says ideas keep failing or repeat, or wants an autoresearch / co-scientist run; also step 2 when check_loop.py blocks a direction."
---

# Research ideation

Files (read only what the step needs):
- references/divergence_round.md — round 2, idea archive, material column, structure-and-scale agent, user seeds.
- references/archives/<project>.md — per-project idea archive ({IDEA_ARCHIVE}).
- references/free_track.md — free / adjacent-field agents, choosing fields, packs, prior-sample check.
- references/method_card.md, references/lenses.md — card schema; lenses and research moves.
- references/naive_and_trace.md — F4b simplest-version check and step-by-step run.
- references/feasibility_gate.md, references/novelty_rules.md, references/quality_tiers.md — optional modules.
- references/full_run.md — the FULL run (Steps 0-7) and optional modules L / landscape / tournament / boost / gate.
- references/failure_modes.md — the failures each rule prevents, with the dated cases. references/run_log.md — runs,
  pilot outcomes, yield. references/persona_log.md — fields and packs used. references/provenance.md — method sources.
- references/project_config_template.md, references/examples/<project>.md — project config ({FIELD} placeholders).
- scripts/paper_search.py (cached, rate-locked HF / S2 / arXiv / OpenReview search), scripts/freeze_first_test.py.

Standing rules (user-set; reasons in failure_modes.md and run_log.md):
- The skill is judged by yield = pilots that passed their frozen pre-registered criterion / pilots run, from the ledger.
- Speed first: fast mode by default; combining existing modules is fine (say which part is new); literature novelty is
  checked later, only on the card the user picks. Never skip the project-record check.
- Generator briefs carry only the hard walls as constraints: no "allowed: X" lines, no user judgements, no directional
  restrictions or method lenses added on the lead's initiative. User judgements are applied by the lead when filtering.
- Generators never see our results or conclusions; difficulties are described as task phenomena, not in the current
  method's internal quantities.
- Every run includes theory agents. Every presented card carries a premise line, checked on saved data where possible; the
  check annotates the card, it never decides whether an idea reaches the user.
- Outside knowledge must come from AI-field work: other AI subfields with ideas not yet carried over (e.g. text-only
  LLM/NLP results for an image project), classic AI/NLP theory, and similar; the one non-AI field allowed is neuroscience /
  cognitive neuroscience of how the brain does the analogous task (user 2026-11-22). Never interdisciplinary 'standard ML applied to
  another science' packs (user 2026-11-22: recombined AI tricks, e.g. RL for drug design gave 0 of 8 items to any card).
- The lead's synthesis keeps each idea in its own frame. Never rewrite ideas into the project's dominant move (archive
  'Dominant moves'); a card whose first test reduces to that move is marked 'slid back' (run 4 on project B: 4 of 5 cards did).
- No ask_user popups to pick: end the turn with the report and wait for the reply in chat.

## Step E — Error-first difficulty analysis (mandatory before generation, both modes)
E1. Classify every wrong question of the current method by failure stage from existing per-question results (zero GPU):
    noise (repeated runs disagree) / information lost by the method (an unbounded or upper-bound condition gets it right),
    split into not written / written but not read / written but insufficient / also wrong under the upper bound, split
    into isolated evidence suffices (context distraction) or not (model cannot at this input quality) / unknown. Count
    each bucket (= its headroom); cross with question type, evidence span and age. Reuse earlier per-question analyses.
E1b. Root cause for every large bucket, by controlled comparisons on saved data: which added ingredient flips the answer —
    higher resolution, the same content as words, the audio track, an explicit list of instances, removing the rest of
    the context, matching the question-only pick, a defective question or label, or nothing (reasoning). Write the
    decision rules before counting, allow several causes, compare with the right-answer group, and name the smallest
    measurement for causes saved data cannot separate. Ideas target causes, never question types.
E1c. Locate the failing computation inside the network (result-analysis tools, a few GPU-h): activation patching from the
    condition that answers right, layer by layer and component by component; logit lens on the correct and the lure
    option; attention mass on the evidence per layer and head; probes for the quantity the task needs. Every readout has
    an other-video control and the right-answer group. Output: "component C fails to compute Q under condition K".
E2. Read 20-50 cases per large bucket; name each difficulty in one sentence; group with counts; say which buckets past
    pilots targeted.
E3. CHECKPOINT: present the bucket table, the difficulties and the past-targets line in plain words and stop (no popup).
    In the same message, one line: the user may add half-formed hunches, one line each, optional (divergence_round.md §5).
E3b. Reach line at the top of the report: a target bucket must be one the upper bound answers right, with its loss stage
    measured by an oracle add-back (own evidence put back vs a random span).
E4. After the user picks: TARGET = the chosen difficulties. Briefs carry their descriptions and counts; every card names its
    difficulty and the most questions it could fix; each card's final check is the bucket-restricted paired difference vs
    control, not only the overall score.

## Fast mode (default; ≈ 2 h)
F-1. Backfill (≤ 5 min, before anything else). From the ledger rows whose source names an ideation round since the last
    run_log entry (`grep -i ideation ledger.csv`), write verdict,
    main number and GPU-h per card into run_log.md "Pilot outcomes" and the cumulative yield; do not start while the last
    run's outcomes are unfilled. For every card or pilot killed by executed evidence, write one requirement sentence in
    task words, without numbers or ledger ids; it goes into the next difficulty descriptions as a requirement, not a ban,
    and is dropped when its source finding no longer applies. A killed card is never repaired in the context that wrote
    it; a retry needs new information. Update {IDEA_ARCHIVE} (divergence_round.md §1): the last run's families and every
    user-proposed direction since then (origin user, "agents missed").
F0. Config (≤ 5 min): reuse project_config.md or references/examples/<project>.md, but never their personas, fields or
    packs (chosen fresh in F1). TARGET in one sentence from E4; if the last run or the records name a bottleneck, propose it; TARGET and the current design go only to in-field method agents. Loop guard: read
    STATE.md, run research-records' scripts/check_loop.py; a direction blocked at level L asks for level ≥ L+1 (or another
    direction) and the shared premise of the recent failures goes into ASSUMPTIONS as an assumption to break.
F0b. Brief hygiene. (1) Only hard walls as constraints (see standing rules). (2) Difficulties as task phenomena with
    numbers. (3) A check_loop block is a card note, not a drop reason, when the user says the direction still has room.
    (4) The data-fed agent gets difficulty facts and failure cases, not an anomaly list dominated by one component.
    (5) List every inherited ban with the failure it came from and re-justify it against the current diagnosis; drop it
    (ask the user once) or keep it only as a card field "how it differs from failures X".
F0c. Generator set: (a) 3-4 adjacent-field agents, each a researcher of another AI subfield (never an interdisciplinary 'ML applied to X' field) where the same abstract problem
    exists, reading its own randomly sampled pack; (b) 2 theory agents (e.g. attention / associative memory; expressivity
    of attention vs linear recurrence), each returning a simplified failure model, a prediction checkable on saved data and
    a method derived from it; they may get the architecture outline; (c) 1 in-field method agent; (d) 1 structure-and-scale
    agent (divergence_round.md §4); (e) 1 seed agent when the user gave hunches (§5). Remote fields only when the user asks.
    Layer indices and KV details from E1c stay with the lead, used to check whether a card acts on the failing step.
F1. Inputs (≤ 15 min). Fields: pick by free_track.md "Choosing the knowledge sources" (different standard solutions, not
    yet used on the project, per persona_log.md); if the last run's outside share was below half, every field must differ from
    the last run and the report's first lines say what changed; otherwise the run does not start. Packs: 8-12 randomly sampled papers per field (paper_search.py, S2 fields filter; hf_search if S2 is
    down; a field without a pack is not used; drop and resample papers whose contribution is standard ML applied to a non-AI domain), built in one background cell; log field, pack and model in persona_log.md.
    Free briefs: one world-problem sentence without bottleneck numbers; FIXED_FACTS as plain numbers without the current
    design; MECHANISM_LOCI listed side by side, unweighted ("frozen" and "must train" are assumptions, not facts); the
    assumption list with at most a third about one component; the archive families (names + one-sentence mechanisms only)
    as "already explored — go elsewhere or name the mechanical difference". anomalies.md: numbers only.
    failure_samples.md: 12-20 cases stratified by type, question and answer WITHOUT the option list, each condition's
    answer right/wrong, what the memory held at the evidence moment. One free agent also gets 8-10 recent home-field
    titles (titles only, as a post-cutoff stimulus). Every pack-reading agent returns its materials list first (§2); the
    lead pulls 6-10 recent home-field papers with abstracts for the user's material column only. Breadth samples (4-6
    draws of 5 seeds) and the critic round are optional, run when the user asks.
F2. Round 1 (~10 min): all F0c agents in parallel, without seeing each other (dispatch wait=False, collect in a background
    cell with host.collect(fids, timeout=1500)). Adjacent-field agents follow free_track.md; one of them also gets anomalies + failure cases. The in-field method
    agent gets PROBLEM, walls, FIXED_FACTS, TARGET, anomalies, failure cases (no literature, no conclusions) and one lens
    from lenses.md (rotated across runs, logged in run_log.md); it returns 4 method cards (method_card.md) over ≥ 3 loci,
    ≤ 2 per locus. The skill prefers neither training nor training-free mechanisms. Give every agent an output_schema.
F2b. Round 2 (~10-15 min; §3): the lead groups round-1 output into families, anonymous (no agent, field, ranking or vote
    count), plus the archive families. Each round-1 agent is resumed with this map and returns 2 ideas outside every family
    (nearest family + mechanical difference) and 1 build-on of another agent's idea at another scale or structure. No
    critique, voting or leader agent.
F3. Method cards (1 agent, ~10 min): every tethered seed becomes a card inside the hard walls, keeping the seed's inverted
    assumption where a wall allows it and its seed sentence verbatim. Seeds that only work by breaking a wall or exploiting
    the answer format, and feral seeds, go to the appendix as directions. The lead marks a card "slid back" when its
    inverted assumption no longer holds; the seed then stays in the main body as a direction.
F4. Record check (lead, ~5 min): per card one prior-check line from ledger.csv / SYNTHESIS / closed.md (ids + numbers):
    not done / done and failed / done but details suspect. 'Done' needs the same variable measured (name it and the
    ledger id); a test of a related variable is 'related, not done' (run 4: unseen local structures was misfiled as done
    because a caption co-occurrence test existed). Merge duplicates; drop nothing silently. Run check_loop.py
    --proposal per card; a blocked direction at a blocked level or a near-duplicate without new evidence goes to the
    appendix with the script line.
F4b. Premise check on saved data (mandatory, zero GPU, ~30-45 min; lead or 1-2 CPU agents, fresh checkers for (4)/(5)).
    Per candidate card: (1) the premise as one testable sentence and the number or fact it rests on; (2) if {SAVED_DATA}
    can test it, run the check and write the number with CI into the card; if not, name the smallest measurement
    (≤ 2 GPU-h), which becomes the first test; (3) contradicted → appendix with the number; uncheckable → "premise
    untested". Look for the known slips: number from the wrong population; a share compared with nothing instead of the
    count-only expectation; content assumed in a state a swap test placed elsewhere; a gain credited to a component a
    later ablation removed. Say what each card predicts under the control that killed the recent pilots.
    (4) Simplest version and (5) step-by-step run, by fresh agents that did not write or merge the card
    (naive_and_trace.md): (4) build the simplest version for the same difficulty, check whether it was run, compare on
    saved data or a tiny instance, label solves / equivalent / not applicable, and state the card's observation premise;
    (5) rewrite the card as numbered steps, run them on a tiny instance, try to break every "always / exactly / by
    construction" claim, check the first test's form (one named variable; a control that predicts the outcome). A finding
    blocks only with executed evidence; checkers report, they do not repair.
F5. Quick rank (~5 min): expected effect × chance the first test passes × cost; an idea is never moved out of the main
    body for being uncheckable on saved data; keep at least one card that is not a
    component tweak. "Equivalent" or "broken" cards (executed evidence) go to the appendix and become requirements for the
    next run; incremental cards may be presented, marked. No tournament. No locus above half of the presented cards
    (a cap, never a floor). Level-3/4 free seeds enter the main body even without a card. At least one slot goes to a
    round-2 idea in a new family when one survives F4b; round-2 and structure-agent ideas whose premise saved data cannot
    test are presented as "premise untested", not ranked out. Triggered by a block: at least half the cards level 3 or 4.
    Project blocked at every level: rank by what the result would change about the claim, write TARGET as "which claim
    survives the control that killed the recent pilots", expect premise measurements rather than cards, say so in the header.
F6. Present 4-6 cards ({OUTPUT_LANGUAGE}).
    Header: cumulative yield (passed / run, GPU-h); fields and packs; what changed since the last run; each agent's
    outside share; cards per locus; checked / untested / dropped premises (and how many by (4)/(5)); new-family share per
    round vs {IDEA_ARCHIVE}; material items reaching presented ideas N of M and the step where the others were lost; user
    seeds used.
    Per card: first a plain paragraph of 3-5 sentences (what the system would do differently while watching, why that might
    answer more questions, the first test and what result kills it); then the technical fields: one-sentence method;
    stored / written / read; online-adaptation part; prior-check line; premise line; simplest-version line and step-by-step
    verdict; first test + kill criterion + GPU-h; source agent and stimulus; seed sentence for free seeds (copied by code)
    with the "slid back" mark; a provenance line separating agent text, lead merges, lead-computed numbers and lead changes
    to the first test.
    Material column (§2): every agent's materials list plus the recent home-field papers, built by code, grouped by field,
    unmerged and unfiltered, translated into {OUTPUT_LANGUAGE} (paper sentences stay verbatim). Then a digestion step: the
    lead or one fresh agent reads the material column and writes up to 5 directions straight from single items, each in the
    item's own frame, shown in their own section 'from the material column' (run 4: 9 of 64 items reached any card). Appendix: wall-breaking directions, feral seeds, cards blocked by check_loop.
    End with one line that the user can pick, ask about any card or ask for more. Only on "你决定" does the lead choose.
    After the pick: module L may run in the background (full_run.md Step 4b; quick = HF only, ≤ 10 queries per idea; plus
    the lineage tree of novelty_rules.md §Lineage); zero-GPU premise tests on saved data run without asking. Before
    the pilot, freeze the first test with
    `scripts/freeze_first_test.py freeze`
    and write `first_test_sha=<sha>` into the ledger notes; `check` it when analysing. A changed test is a new card with
    its own row; yield counts frozen tests only.

## Idea levels and moves
1 component (change one part) · 2 structure (a new component or representation) · 3 reframe (change the problem, claim,
task or evaluation) · 4 phenomenon (a new measurable effect that carries a paper). Each idea also names its research move
(lenses.md): replace, decouple, formalise, invert, new measurement, new signal, synthesis. Models over-produce
"link / unify A and B" ideas: at most one synthesis idea per agent.

## Failures these rules prevent (details and dated cases: failure_modes.md)
1 anchoring on our own results · 2 re-inventing recent papers · 3 judges picking the safe idea · 4 building on unreliable
papers · 5 untested causal links · 6 patch-only output · 7 homogeneous samples · 8 the same prior for every agent ·
9 anchoring through the side door (design or bottleneck numbers in briefs) · 10 collapse onto one mechanism locus ·
11 premise untested before GPU · 12 equivalent to the simplest version, or broken when executed · 13 outside modules
ground down to repeats; isolated same-model agents converge (debate is not the fix: it raises conformity).

## Practical notes
- S2 rate limits, expected costs, quick mode and the full-run artifact list: full_run.md "Practical notes".
- Give sub-agents an output_schema; never call
  export.arxiv.org or api.semanticscholar.org directly (use paper_search.py; sub-agents use hf_search + web_search).
- Save as artifacts: config, anomalies.md, failure_samples.md, briefs, packs, raw agent outputs, the family map, the
  card table, F4b scripts and outputs, the report.
- Every pilot's ledger row: source = 'ideation 第 N 轮（<idea name>）', notes carry first_test_sha.
- A failed pilot is not closed at once: list ≥ 3 causes at different levels (implementation / design or evaluation /
  hypothesis) and test the cheapest discriminating one; only evidence for "hypothesis wrong" closes it.
- run_log.md per run: counts per agent and level, where each presented idea came from, which seeds the user promoted,
  new-family share, material survival, F4b verdicts vs later outcomes, yield per level (passed / run). At most ~2 waves of agents without the user's say.
- After a run on a new project, save its filled config to references/examples/<project>.md (no PERSONAS line) and start
  its archive.
