# Free track: unconstrained divergent agents (Step 3A)

Purpose: get the tail of the idea distribution, which the constrained pipeline cannot reach. A language model asked for ideas
returns the likeliest ones. Every constraint, schema field and filter pulls output further toward the centre. The free track
removes all of them for 2 agents and hands their whole output to the user, who does the filtering. Expect roughly a third
useless, a third interesting but not usable as stated, a third worth pulling on. If every seed looks sensible, the run
collapsed back to the centre; say so in the report.

## What a free agent receives (brief_free_<A|B>.md; lead writes them)
Reading nothing is NOT freedom: with no input both agents are driven by the same model prior, which is the field's average
(LLMs aggregate knowledge into one distribution, Deng et al. arXiv 2602.20408; prompting tricks raise single-idea novelty but
outputs stay in a shared semantic space, IDEAFix arXiv 2606.00875). So the rule is: withhold ANCHORING input (same-field
landscape, ordinary solutions, our conclusions, the current method), and supply PERTURBING input the prior cannot contain.
Every free agent gets:
- The problem area in ONE sentence about the world, not about our method.
- The assumption list from Step 0, ALL of it, hard walls marked. Free agents may invert hard walls; such seeds are labelled
  `breaks wall N`, and the user decides whether the wall stays.
- A KNOWLEDGE SOURCE that differs per agent — this is the point of the free track: same-model agents given the same
  input sample the same prior. Each free agent gets a different other-field paper pack (8–12 papers, see Pack B) and is
  addressed as a researcher of THAT field reading these papers ("you work on memory consolidation during sleep; these are
  papers from your area"). The persona is nothing more than the reader of the pack; it is never an everyday occupation
  and never a field whose standard solution is the project's current method. Research-ideation systems that use
  personas use other-discipline scientists (Virtual Lab: immunologist / ML specialist / computational biologist; VirSci:
  real scientist profiles, best at 50 % out-of-field members; SIGDIAL 2025 2507.08350: field personas on the proposer
  give the highest idea diversity), and persona prompting alone yields only marginal gains (2606.08251), so the pack
  carries the partition and the persona only labels it. Fields rotate per run (references/persona_log.md). Optional: one
  agent on another model (`model=`), which partitions the prior without any persona.
- A DIFFERENT stimulus pack per agent (this is what partitions the prior):
  Both agents get an other-field paper pack from DIFFERENT fields (the field is the agent's persona). In addition:
  Pack A (our data, not in any prior): anomalies.md (numbers only) + failure_samples.md: 12-20 concrete failure cases
  stratified by question type (question and correct answer WITHOUT the option list, each condition right/wrong, the
  memory's content for the evidence moment, e.g. the model's own descriptions). Run 6 showed option lists pull seeds
  toward answer-format tricks. Concrete failures provoke explanations nobody has written down.
  Pack B (outside the prior's centre): 8-12 papers from other fields, retrieved by structurally similar queries in those
  fields' vocabulary (S2 fields-of-study filter) and then RANDOMLY sampled from the hits, never top-ranked (ranking returns
  the papers everyone cites); plus 8-10 randomly sampled titles of home-field papers from the last ~2 months (after the
  model's knowledge; titles only, given as provocations, not as prior art to avoid).
- FIXED_FACTS as plain numbers ONLY (model size, bytes per stored token, window, state size, budget, benchmark size, noise
  floor) so byte or cost arithmetic is not guessed (run 6: an agent assumed the architecture and overstated the window by
  ~5x), PLUS MECHANISM_LOCI (below). Neither "frozen" nor "trained" is stated as a fact: whether anything is trained is an
  assumption on the list, invertible in both directions. The design of the current method (its write rule, prompts, merge rule, read position, cost) does NOT go in: that
  is anchoring input and belongs in the method-agent brief only (run 10 put the whole text-channel design in FIXED_FACTS
  and every free seed became a note-writing variant).
- MECHANISM_LOCI (both agent types): what the walls allow to change at EACH locus, listed side by side with equal weight —
  parameters (e.g. LoRA on any layer, a retention scorer, a read or gating head, fast weights, a small writer model) and the
  label-free signals that could drive them during the stream (later attention to a token, next-chunk prediction error,
  agreement between two readings, delayed labels from later frames, the model's own confidence); states (recurrent state,
  KV, what may be reset or restored); stored objects (tokens, hidden states, codes, counts, frames at other resolutions);
  inference algorithm (read order, budget rule, retrieval, decoding, multi-pass); text (what the model writes or reads as
  words). Listing every locus is what keeps an agent from seeing only the locus the problem sentence happens to mention.
  No locus is recommended.
- The problem sentence names no bottleneck and no number about our own components ("its own text adds only ~1%" in run 10
  turned the seeds into "how to write the text better").
- Assumption list: at most one third of the entries may concern one component of the current method (run 10: 9 of 19
  assumptions were about the text record). Component-level assumptions beyond that quota go to the method agents only;
  the free agents get the project-level ones (task, input, model, memory form, claim, success).
- Instructions: do not search or recall the home-field literature; at most 3 web searches, only for other-field facts
  suggested by the pack; every seed cites the pack item, persona or assumption it came from.
- Optional: if another model is available through `model=`, run free agent B on it (2605.10574).
- Full run: free agent B also gets agent A's seed handles and must be orthogonal (IDEAgent 2607.22375 sequential memory).
  Quick mode: run A and B in parallel; the different packs do the partitioning.

## Prior-sample check (lead; ~2 min; tells whether the run collapsed to the prior)
Before or while the free agents run, ask the plain model (`host.llm`, same model as the agents, plus the reasoning default)
"give 15 research ideas for <the one-sentence problem>" with no other input. Save as prior_sample.md. After the agents
return, a judge call labels each top seed against the prior sample: `same` (one prior idea already says it), `near`
(same core operation, different detail) or `outside`. Report the share of `outside` seeds per agent. If fewer than half are
`outside`, say in the report that the run collapsed toward the prior. HARD RULE for the next run on the same project: both
fields (and their packs) must change, and the report's first lines state what was changed; a run that reuses a field is
not started. (Runs 6, 9 and 10 all reported < half outside and nothing was changed between them.) Also ask the prior
sample which other fields it would borrow from; those are the modal fields and are excluded.

## Choosing the knowledge sources (lead, ~5 min, before writing the briefs)
Why: a persona "whose daily work shares the problem's structure" is, for a note-taking method, a note-taker, and a
note-taker cannot invert "the second memory is a written re-description". Runs 6, 8, 9 and 10 gave free agent A the
court stenographer every time (the example config listed four record-keeper roles); run-10 A repeated 6 of its 8 seeds
from runs 8–9. The everyday-persona evidence the skill once cited (2602.20408) is from consumer-product ideation, not
research. What differs between free agents must be WHAT THEY READ, not only who they pretend to be.
1. Pick two fields per run whose problems share the constraint (bounded memory, one pass, questions later) but whose
   standard solutions differ from the current method and from each other, AND sit at different mechanism loci (one field
   may reason in losses and parameters, another in stored objects or indexes, another in signals and states; which pair of
   loci is used rotates across runs via persona_log.md, so no locus is a standing pick). Candidate fields: other AI subfields
   with ideas not yet carried into the home field (for an image project: text-only LLM/NLP results such as compositional
   generalisation, knowledge editing, round-trip evaluation; continual / meta-learning, fast weights, test-time training, KV
   compression, hypernetworks), and classic AI/NLP theory (e.g. dynamic semantics, belief revision, the frame and
   ramification problems), plus neuroscience / cognitive neuroscience of the analogous human ability (the only non-AI
   field the user accepts). Not interdisciplinary 'standard ML applied to another science' fields (user 2026-11-22). The field
   whose standard solution IS the current method is excluded while that method stands.
2. No field is reused on the same project until all logged fields have been used once (references/persona_log.md: per
   project and run, the field, the pack artifact, the model, and the agent's outside share). Append in F1 of every run.
3. Build each field's pack with scripts/paper_search.py in that field's own vocabulary (S2 fields-of-study filter), 8–12
   papers RANDOMLY sampled from the hits (never top-ranked). The agent reads the abstracts before step 1 of the procedure.
4. Breadth before depth. Before the two deep agents run, draw 4–6 short samples (5 seeds each, ~2 min, `host.llm` or
   cheap sub-agents) under different conditions — each field pack alone, our data alone, no input at high temperature,
   another model if available — deduplicate, and hand the two deep agents the handles of seeds already drawn so they must
   be orthogonal. Breadth of the sample pool raises coverage more than depth of one persona (2607.20429; Virtual Lab's
   parallel meetings; population-based hypothesis search).
5. One critic round. After the deep agents return, one fresh agent per map writes the strongest objection to each top seed
   (counter-example from the failure cases, a reason the inversion changes nothing, or a hidden dependence on the current
   method); the original agent revises once and may drop or split seeds. Critics raise quality without lowering diversity
   (2507.08350; Virtual Lab's Scientific Critic). The critic sees the seeds and the packs, not our results.

## Procedure the free agent follows (adapted from Wonder Pill, github.com/ara-mkr/Wonder-Pill, MIT; paraphrased)
1. Oddity: one quick pass over the anomaly list (and at most 3 web searches) for the single most uncomfortable fact,
   something that should not work but does, or two facts that do not fit together. Drop it if nothing is genuinely odd.
2. Assumptions: take the given list and add 2-3 of its own that nobody states (prefer the unstated ones; e.g. "the answer
   must come out of the same model", "memory is decided before the question", "the benchmark measures what we care about",
   "the video is the only input", "the system must be finished before the question arrives").
3. Inversion: for each of 5-7 assumptions, write the inversion as ONE full sentence naming the changed mechanism or
   consequence (a stranger reads it cold and knows what changed). "What if memory were different?" is rejected;
   "What if the system stored the questions it expects instead of the video, and answered by checking which expected
   question came true?" is accepted. Every seed must name the assumption it inverts. No free invention without a named
   assumption: that is the rule that keeps wild ideas specific.
4. Distribution sampling (Verbalized Sampling, arXiv 2510.01171): before developing, list 10 directions with a rough
   probability that a typical researcher in the area would propose each. Develop mainly those below 10%.
5. Follow-ons: each inversion gets 2-3 "and if that is true, then ..." follow-ons, run through different dimensions:
   scale (1000x longer video, or a 10-second one), time (answer before the event happens, memory that runs forever),
   reversal (swap cause and effect, the question writes the memory), audience (a different user of the memory: a second
   model, a human, a search engine), material (store something other than tokens: programs, questions, counts, errors),
   channel (another modality or signal: audio, the model's own surprise, its gradients), causality (the output is the input),
   LOCUS (move the mechanism to another locus, in either direction: learned instead of written AND written instead of
   learned; held in state instead of stored, decided by an inference rule instead of by weights, fixed instead of adapted;
   name what would carry it and which signal available during the stream would drive it). Every tree must run the locus
   dimension on at least two branches, and the moves must not all point the same way.
   Vary the dimensions across branches; depth may be uneven (1 hop for a dead thread, 4 for a live one).
6. Killing: a seed may be dropped only for being a dead end (nothing more to ask once you stand in it), never for sounding
   implausible, expensive or hard. Each dropped seed keeps three lines: derivation, flaw, and why the flaw was disqualifying
   (stated as a generativity judgement, not a plausibility one).
7. Gut check: one line per branch, "this only gets interesting if the hard part is actually X, not Y".
   Tag each seed `tethered` (something could be built or measured from it) or `feral` (pure provocation). Never prune feral.
   Also tag each seed's mechanism LOCUS: training signal / parameters (weights, adapters, fast weights, scorers) / state and
   architecture (KV, recurrent state, read path, attention) / stored object (hidden states, codes, gradients, counts) /
   inference algorithm / text (what the model writes or reads as words). Spread: no single locus holds more than half of
   the top seeds, whichever locus the problem sentence happens to mention; a seed at any locus names the concrete part
   that carries it. This is a cap on collapse, not a preference: run 10 (text-record target) collapsed onto text (cards
   with 5–9 training-level terms against 63–216 note-taking terms), run 11 collapsed the other way after a training floor
   was added (14/20 cards at parameter level). Neither direction is wanted.
8. Headline: for each tethered seed, the paper title and the one sentence a reader would believe afterwards that they did
   not believe before.

## Output (one markdown file per free agent, plus the critic's objections and the revised table; saved as artifacts)
- A tree in markdown: assumption -> inversion -> follow-ons, with tags, gut-check lines, headlines and the source
  (oddity / persona / assumption) of each seed.
- A scrap list (dropped seeds with their three lines).
- 5-8 top seeds in a short table: handle | inverted assumption | breaks wall? | tethered/feral | locus | headline | gut check.
No pilot, no kill criterion, no mechanism fields, no feasibility comments.

## What happens to free seeds afterwards
- Fast mode F3: each `tethered` top seed becomes a method card (references/method_card.md) inside the hard walls; seeds that
  only work by breaking a wall or exploiting the answer format stay as directions in the appendix. The card keeps the
  seed's original inversion sentence verbatim in a field "seed sentence"; it is shown next to the card in the report so the
  user can see how far the translation moved. If the card is a variant of the current method or of an ordinary solution
  (the inverted assumption no longer holds in the card), the lead marks it "slid back" and keeps the original seed in the
  main body as a direction, not only in the appendix. Level-3 or level-4 free seeds go to the main body even when no card
  could be written for them inside the walls.
- Full run Step 3C (translator, a fresh agent): each `tethered` top seed is written as a research idea in the direction-level schema
  (abstract first, then the premise test). Rule: keep the inverted assumption. If the translation slides back to a variant
  of the ordinary solutions or of our current method, it is a failed translation; mark it and keep the original seed.
- Feral seeds and seeds that break a hard wall are not filtered, judged or gated. They go to the report's free-track
  appendix unchanged, for the user to read. The user may promote any of them.
- Literature collision check is optional (module L): run it on the card the user picks, not on every seed.
