# Full run and optional modules (moved verbatim from SKILL.md on 2026-11-22). Placeholders {FIELD} refer to project_config.md.

## FULL RUN (only when the user asks for it)

## Step 0 — Project config + assumption audit (lead; ~10 min; before anything else)
Copy references/project_config_template.md to `project_config.md` and fill every field. Fields marked (user) come from the
user's own words or an existing brief — never invent constraints; if a (user) field is unknown, ask once with `ask_user`.
If the project has a design document (e.g. `DESIGN.md`), fill PROBLEM, CONSTRAINTS, FIXED_FACTS, STORYLINE and the current
method from it; DESIGN.md wins over memory and over references/examples/. Only its hard-constraint section is binding.
Its evidence chain and results are OUR results: they go to Step 4 filters, judges and the numbers-only anomaly list,
never as conclusions into generator briefs. Otherwise start from references/examples/ for the same project.
Assumption audit: write ASSUMPTIONS, 8–12 load-bearing assumptions the whole project makes, stated plainly as premises
(load-bearing = if it stopped being true, the shape of the work would change). Cover the task, the benchmark and metric,
the model, the memory or method form, the paper claim, and what counts as success. Prefer the ones nobody states. Mark each
`hard wall` only if the user confirmed it (DESIGN.md hard constraints or the user's words); everything else is `invertible`.
Show the list to the user once with `ask_user` ("which of these may agents break?"); if the user does not answer, use the
marks as written.
TARGET: a one-sentence gap for the component track (e.g. 'keep the semantic information captions carry within the 4K
window under online TTT'). If the user has none, propose 2-3 from SYNTHESIS open questions and DESIGN open items. The free
and direction tracks never see TARGET. Save `project_config.md` as an artifact. Below, `{FIELD}` means its config value.

## Step 1 — Literature landscape + ordinary solutions (lead or 1 sub-agent; ~20 min)
- Search ≥ 6 query formulations built from {SEARCH_TERMS}, across four families: (a) exact problem + failure axis, alternate
  terminology; (b) closest mechanisms and simpler variants; (c) the same challenge in {ADJACENT_FIELDS}; (d) negative results,
  limitations, replications. Window: last 18 months + top venues of the last 2 years. Sources: {LOCAL_LITERATURE} first, then
  build ONE shared corpus with scripts/paper_search.py: `build_corpus(queries, out='corpus.jsonl')` runs Hugging Face paper search
  (~120 hits/query with abstract, GitHub link), Semantic Scholar relevance search (100/query; only when the cell declares
  credential S2_API_KEY, else skipped), and newest-first arXiv per query. Aim for 15–30 queries → 1–4k records in ~15 min.
  For family (c) pass `s2_fields_of_study=` (S2's fixed list, e.g. 'Biology,Psychology' for neuroscience; an unknown name
  raises) — HF only indexes ML papers. For seminal work use `s2_bulk(q, sort='citationCount:desc')`. Get the script with
  `host.skills.read('research-ideation','scripts/paper_search.py')['content']` (repl) and write it into the workspace.
  `web_search` for blogs/code/venue pages. OpenAlex only if a key is configured. Save corpus.jsonl as an artifact.
- Run `annotate_venues()` on the 40–80 most relevant records and apply references/quality_tiers.md.
- Read abstracts (intro/method when mechanism matters) of the 15–30 most relevant. The helper logs every live query to
  lit_cache/search_log.jsonl; add `web_search` queries by hand. Never conclude "nobody did X" from a failed search.
- Write `landscape.md`: mechanism families along {MECHANISM_FIELDS} (and by training/selection signal), 2–3 papers each with
  id, open problems stated by ≥ 2 papers, contradictions, assumptions everyone makes; each family's evidence tier (A/B/C).
- Write `ordinary_solutions.md`: the 2–3 approaches a competent researcher would build first. Freeze it before any generator runs.
- Pick 3–5 specific inspiration papers per cross-field lens — specific papers, not a field name; prefer tier A/B. For
  cross-field retrieval search the other field's own vocabulary (S2 fields filter); free-form "find something from another
  field" stays inside the home field (Idea-Catalyst, arXiv 2603.12226).

## Step 1b — Anomaly list (lead; ~10 min; only if {RECORDS} contain numeric results)
From {RECORDS} and {SAVED_DATA}, list 6–12 observations that are surprising, unexplained or contradict each other, as numbers
only: condition, metric, value, CI, n. No interpretation sentences, no "this shows", no banned list. Include cross-experiment
patterns as plain counts (e.g. "of 9 components that stored information outside attention, 0 beat the other-video control").
Save `anomalies.md`. It feeds the free track, the anomaly interpreters and the judges.

## Step 2 — Briefs (lead writes from the config; save each as an artifact)
- `brief_free.md` (free track): per references/free_track.md — problem in one sentence, anomalies, the full assumption list
  with hard walls marked, one everyday persona. Nothing else.
- `brief_direction.md` (direction track): {PROBLEM} about the world; the assumption list; {RESOURCES}; anomalies. No
  CONSTRAINTS section beyond the hard walls, no pilot budget, no TARGET, no current method.
- `brief_blind.md` (component track): {PROBLEM}; {CONSTRAINTS} verbatim; {FIXED_FACTS}; {RESOURCES} and {PILOT_BUDGET};
  {STORYLINE} marked optional; {IDEA_TYPE}; TARGET. Must NOT contain our results, our conclusions, a banned list, or
  pointers to {RECORDS}. `brief_landscape.md` = blind brief + landscape.md + ordinary_solutions.md with the instruction
  "awareness, not avoidance — every idea must state the consequential step the ordinary solutions lack".

## Step 3 — Diverge (parallel sub-agents, `host.delegate(list, wait=False)`; 9 agents)
3A. Free track, 2 agents (references/free_track.md). They read no home-field literature but get DIFFERENT stimulus
    packs the model prior cannot contain: A = anomalies + concrete failure cases; B = randomly sampled other-field papers +
    titles of the last ~2 months. Run the prior-sample check alongside. Full run: B also sees A's handles (sequential);
    quick mode: parallel. Output: a seed tree, a scrap list, 6–8 top seeds. No schema, no pilot, no feasibility.
3B. Direction track, 2 agents. Each picks 2 `invertible` assumptions (different ones per agent) and for each writes, in this
    order: (1) paper title; (2) a 5-sentence abstract; (3) the one claim of figure 1 and what a reader in the field would
    believe afterwards that they did not before; (4) which assumption it breaks and why the field holds it; (5) the core
    premise that must be true for the paper to exist, and the cheapest measurement that could falsify it (existing data
    first); (6) level (structure / reframe / phenomenon) and research move; (7) closest work the agent knows of; `dedup_key`.
    The method is derived from the claim, not the other way round. Give each agent one lens from references/lenses.md
    "Direction lenses".
3C. Translator, 1 agent, after 3A returns: turns each `tethered` free seed into the 3B schema, keeping the inverted
    assumption (a translation that slides back to an ordinary solution or to our current method is marked failed and the
    seed is kept as is). Feral seeds and wall-breaking seeds are not translated; they go straight to the report appendix.
3D. Component track, 4 agents, split pool: 2 receive `brief_landscape.md`, 2 receive `brief_blind.md`, each with ONE lens
    (structural-gap, pattern, or cross-field lens WITH the 3–5 inspiration papers). Each returns exactly 3 ideas: hypothesis;
    mechanism argument "failure F follows from assumption A; operation M changes quantity Q; so predict O under condition C";
    source analogy/paper; {MECHANISM_FIELDS}; what changes (trained parameters, state, stored object or inference rule) and by which signal; the TTT or online part if the
    project requires one; the consequential step missing from the ordinary solutions; why it could beat {STRONG_BASELINE};
    could more compute/data/tuning alone explain the gain; storyline use; pilot within {PILOT_BUDGET} + kill criterion;
    expected effect (share of the gap to the upper bound, with the reason); biggest risk; level and research move; `dedup_key`.
    Rules: one mechanism, few moving parts (a second module or gate needed for the novelty to appear = packaging); at least
    one of the 3 ideas must be level 2 or higher; no evaluation of own ideas.
3E. Anomaly interpreters, 2 agents (only if anomalies.md exists), each with a different half of the anomalies: for each
    anomaly ≥ 2 alternative explanations, then 3 ideas that follow from the least obvious explanation, at least one of them
    level 3 or 4, in the 3B schema. (The single numbers-only interpreter had the best wins per idea in wave 4 and run 5.)
All generators: before writing, list 8–10 candidate directions with a rough probability that a typical researcher would
propose each, and develop mainly the ones below 15% (Verbalized Sampling, arXiv 2510.01171).

## Step 4 — Filter (lead for records; parallel collision checkers for literature)
4a. Records (lead): read {DESIGN_DOC} first, then {RECORDS} (if the project follows research-records: SYNTHESIS.md, then
    ledger.csv, grep closed.md / superseded.md; open single reports only as needed). Class per idea with a prior-check line
    citing record sections: (a) not done; (b) done and failed — cite section + numbers; (c) done but details possibly wrong —
    name the suspect detail. For level 3–4 ideas the check is on the PREMISE: class (b) only if the same premise was
    measured, not if a related component failed. Merge near-duplicates by `dedup_key`; never drop an idea for being "weak".
4b. Literature collision check (sub-agents, ≤ 3 ideas each): extract the idea's 2–4 core claims; ≥ 3 queries per claim (last
    2–3 years, alternate terminology); read abstracts of overlaps; return per idea: closest 1–3 papers (id, what they share,
    what differs, venue status/tier as context), verdict under references/novelty_rules.md (published / delta-clear /
    delta-thin / no-overlap-found), access level, query log. Only "published" with a NAMED paper containing the same mechanism
    (or, for level 3–4, the same claim) removes an idea. NO quality filtering here: weak preprints count as prior art.
    Give each checker the corpus artifact marker and tell it to load scripts/paper_search.py. Order per query:
    `search_corpus(corpus, query)` → `hf_search` → `s2_search` (≤ 5 per idea) → `arxiv_search` (newest first) → `web_search`.
    Once per idea, forward-snowball the closest paper: `s2_citations('ARXIV:<id>', query='<core claim words>')`.
    All live calls go through the helper's disk cache and host-wide rate lock, so up to 3 checkers may run in parallel; never
    call export.arxiv.org or api.semanticscholar.org directly. Checkers that use S2 must declare credential S2_API_KEY.
    Plain-word queries (`abs:"phrase" AND …` returns 0 hits). ~20 queries per idea. Level 3–4 ideas also get 3 queries on the
    claim in other fields' vocabulary (a reframing may be standard elsewhere — that is useful, record it as the source).
- A class-(b) idea that several agents re-invented: flag "looks natural → paper must explain why it fails".
- Convergence across agents = check those first.

## Step 4c — Novelty boost (once)
For every delta-thin idea that is not record-class (b): one sub-agent gets the idea + its nearest 1–3 papers (abstracts) AND the
project records (synthesis file markers) and must change the mechanism or claim (not the wording) so the delta is one sentence
a reviewer could verify, with a prior-check line. Re-run 4b on the changed idea in parallel with Step 5; mark verdicts
provisional. Stop if the change only adds terminology or a module. A boost must not move an idea DOWN a level.

## Step 5 — Pairwise tournaments per level (fresh judge sub-agents)
Two brackets: component + structure ideas in one, reframe + phenomenon ideas in the other. Judges compare pairs within a
bracket ("which is the better paper bet, and why"), never absolute scores. Give judges: filter notes, collision notes,
ordinary_solutions.md, anomalies.md, project records. Criteria named explicitly: novelty delta vs closest paper; impact if it
works (what a reader in the field would stop or start believing; a +1 point patch scores low); expected information whichever
way the first test comes out; feasibility within {RESOURCES} (the full method, not only the pilot); storyline fit (bonus, not a
requirement, in the reframe bracket). Judges weigh expected effect × plausibility, not safety alone. Swap order on close pairs;
≤ 12 ideas all-pairs, else Swiss. Report win counts (ordinal only). Judges list recurring flaws (meta-review).
Same-model judges: say so in the report.

## Step 6 — Evolve once
One sub-agent takes the top 2 of each bracket, their collision notes and the meta-review, and produces ≤ 3 mutations that fix
the recurring flaws without moving an idea down a level. Run them through 4a + 4b quickly.

## Step 6b — Feasibility gate (parallel sub-agents, CPU only; references/feasibility_gate.md)
Component and structure ideas: full gate — causal chain M → Q → T; ceiling from saved data; derivation in a simplified model
CHECKED by a script on {SAVED_DATA} or a brute-force small case; proxy → target link; power from {EVAL_UNIT}; a separate fresh
agent writes the opposing derivation. Reframe and phenomenon ideas: premise-only gate — does the core premise survive the
cheapest check on saved data (or, if none exists, what is the smallest measurement, ≤ 2 GPU-h, that would test it)? A
missing ceiling or proxy link is NOT a fail for them. Verdict PASS / REDESIGN / FAIL with the script output. FAIL ideas stay
in the report with the failing item. ~30–40 min wall.

## Step 7 — Present to the user ({OUTPUT_LANGUAGE}; plain descriptive terms, no coined labels)
Portfolio shortlist of 3–4: at least 1 component or structure idea AND at least 1 reframe or phenomenon idea; if the second
bracket has no PASS, show its top idea with the premise test that is still owed. For each: level and research move; gate
verdict (ceiling, minimum detectable effect and expected effect for component ideas; premise result for bold ones);
prior-check line; closest published work with id and the one-sentence delta; collision-check access level; evidence tier of
the papers it builds on; one-sentence hypothesis; first test with pre-registered kill criterion; how it uses the storyline
(or that it drops it). One recommendation with reasons. Then the free-track appendix: every free agent's top seeds table
(including feral and wall-breaking seeds, unfiltered) with a one-line note on which hard wall each breaks; the user is the
filter here. Carry every sub-agent's declared deviations. List ideas removed as already published, with the paper. Run
experiments only after the user picks.

## Practical notes
- Semantic Scholar (tested 2026-10-26): about half of keyed calls return 429, so each live S2 call takes ~10 s on average;
  budget ~3 attempts per logical call against the 900/day cap; `ps.s2_calls_today()` shows usage. If S2 fails, the helper
  returns [] and the run continues on HF + arXiv.
- Expected cost: config + assumption audit ~10 min, landscape + corpus ~30 min, anomalies ~10 min, generation ~10–15 min
  (free agent 2 waits for free agent 1), collision checks ~30–45 min, boost ~10 min, tournaments ~15 min, evolve ~10 min,
  gate ~30–40 min; whole run ≈ 3–3.5 h. Quick mode (free track only, ≈ 40 min; offer it first when the user wants fresh directions): Step 0 with the
  stored assumption list, Step 1b anomalies + failure samples, Pack B sampling (~5 min), prior sample, 3A in parallel,
  then 2–3 combined translate-and-check agents (3C + 4b using `hf_search` and `search_corpus` only, ≤ 10 queries per idea),
  prior-sample labels, report. No landscape, tournament or gate; the gate runs later only on the seed the user picks.
- Dispatch with `wait=False`, then collect in a `background: true` repl cell (`host.collect(fids, timeout=1500)`).
- Save as artifacts: project_config.md (with ASSUMPTIONS), anomalies.md, corpus.jsonl, landscape.md, ordinary_solutions.md,
  lit_cache/search_log.jsonl, all briefs, free-track maps, raw idea JSON, filter + collision table, tournament results,
  gate_*.md + gate scripts.
- Every pilot's ledger row gets source = 'ideation 第 N 轮（<idea name>）' so yield can be computed from the ledger, and
  notes carry `first_test_sha=<sha>` from scripts/freeze_first_test.py (yield counts a pilot as passed only against its
  frozen criterion).
- A failed pilot is not closed at once: list ≥ 3 causes at different levels (implementation / design or evaluation /
  hypothesis), test the cheapest discriminating one; only evidence for "hypothesis wrong" closes it.
- run_log.md per run: counts per track and per level, which track and level each shortlisted idea came from, which seeds the
  user promoted from the free appendix, gate verdicts vs outcomes. Yield per level = pilots passing their criterion / pilots
  run. After 2 runs decide whether the free and direction tracks earn their cost and whether the landscape/blind split stays.
- Keep the whole run to ~2 waves of agents; do not loop more without the user's say.
- After a run on a new project, save its filled config (with the assumption list) to references/examples/<project>.md.
  Examples carry no PERSONAS line; the fields and packs used live in references/persona_log.md and are chosen fresh each run.
