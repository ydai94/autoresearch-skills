# Failures this skill prevents — full text (moved from SKILL.md on 2026-11-22; SKILL.md keeps one line each)

1. Anchoring on our own work: generators given our results, conclusions and a banned list re-analyse our own experiments.
   Generators never see our results or conclusions (anomaly agents see numbers only).
2. Re-inventing recent papers: in the full run every idea gets a literature collision check; in fast mode only the card
   the user picks (module L), because the check was the largest single block (run 6: 15–17 of ~60 min, together with translation; full run: 30–45 min)
   and the user prefers speed.
3. Selection toward the safe/obvious: judges ranking "best bet" pick the most natural idea. Judges see collision notes, levels
   compete in separate brackets, and the shortlist is a portfolio.
4. Building on unreliable papers: evidence and inspiration papers get a quality tier and a claim audit (never applied to the
   collision check).
5. Untested causal links: every shortlisted idea passes the feasibility gate (Step 6b) on CPU before any GPU pilot.
6. Patch-only output: a narrow target, a mechanism schema, a pilot budget and five filters together allow only component
   tweaks (waves 4 and 5: every pilot idea was a component change; yield 0/4). The free and direction tracks have no
   schema, no pilot field and no budget, and their output reaches the user even when the judges dislike it.
7. Homogeneous samples: same-model agents with no input all follow one prior. Free agents get different perturbing
   stimulus packs (our failure cases, randomly sampled other-field papers, post-cutoff titles) and different personas; a
   prior-sample check measures how many seeds fall outside what the plain model says unprompted.
8. Same prior for every agent: same-model agents that read the same input (or only differ by an everyday persona) sample
   one prior and return the same seeds every run (court stenographer in runs 6, 8, 9, 10: index, dictionary, gap marks,
   read-back each time). Research-ideation systems partition the prior by what each agent READS — other-field scientists
   with their own literature (Virtual Lab, VirSci, 2507.08350) — and persona prompting alone gives marginal gains
   (2606.08251). So each free agent gets a different other-field paper pack and is the researcher who reads it; fields rotate
   per run (references/persona_log.md); a sub-half outside share forces a field change before the next run; breadth
   samples precede the deep agents and a critic round follows them.
10. Collapse onto one mechanism locus: when the target names a channel, the facts fix one locus as given ("frozen model",
   or equally "must train"), and the persona or field reasons at that locus, every idea lands there (run 10: text only,
   5–9 training-level terms vs 63–216 note-taking terms; run 11, after a training floor was added: 14/20 cards at
   parameter level, all 20 with a TTT part). Every seed and card carries a mechanism locus; briefs list what may change at
   every locus side by side; the free tree runs a "locus" dimension that moves seeds in both directions; the two field packs
   come from fields whose standard solutions sit at different loci; the two method agents hold different lenses; presented
   cards keep the locus spread (no locus above half). The skill itself prefers neither training nor training-free methods.
11. Premise untested before GPU: 15 of 15 ideation pilots through run 11 failed, ~86 GPU-h; in run 5, run 8 and run 11 the
   killing fact was already in saved data (state-swap gate, share vs entry-count expectation, evicted vs surviving tokens).
   Fast mode F4b checks every presented card's premise on saved data first; kill rules carry an accuracy floor on their
   own (run 8: "A and B" let a −9.0 step pass) and share thresholds are compared with the count-only expectation.
   Seven skill revisions changed the generator side without yield data; the generator side is frozen until yield moves.
12. Equivalent to the simplest version, or broken when executed: a card reads fluently but its extra part never changes
   the output (a fixed shift that an earlier tuning run already covered), or its steps fail on a tiny instance. Fast mode
   F4b (4)/(5) has a fresh agent build the simplest version independently and run the card's steps; the first test is
   frozen by hash before the pilot (source: ResearchStudio-Idea / IdeaSpark design notes, arXiv 2607.04439 — only its
   execution-based checks are taken; its conference-acceptance statistics are not used).
13. Outside modules ground down to repeats; isolated same-model agents converge: pack papers carry unusual modules,
   but translation, merging and checks turn them back into the same few families (19 video-memory runs in ~10
   families, all inside the existing pathway; the two pathway-level directions came from the user). Fast mode keeps
   a per-project idea archive as a push, runs a second round against the anonymous family map, adds one
   structure-and-scale agent, and hands the user the raw material column with a survival count
   (references/divergence_round.md). Unstructured debate is not the fix: it raises conformity.
9. Anchoring through the side door: the current method's design in FIXED_FACTS, bottleneck numbers in the problem sentence,
   or an assumption list dominated by one component turn "invert an assumption" into "vary that component" (run 10).
   Free briefs carry numbers only, no component design, and at most one third of assumptions about any one component.
14. Lead synthesis grinds fresh material back into the dominant move (project B run 4, 2026-11-22). Packs held new items
   (unseen local structures, edits that hold only in the edited phrasing, implanted-belief depth, same task with another
   observation mask); the lead wrote 4 of 5 cards as 'variable X predicts which route wins on the saved cells', the premise
   gate used only saved cells, and the material column was never digested (9 of 64 items reached a card). User: '原材料里面
   还是有些新鲜想法的啊，为什么最后总结出5个和之前的差不多的'. Fix: ideas keep their own frame, premise checks annotate
   only, a digestion step writes directions straight from material items, packs come from AI-field work only.

