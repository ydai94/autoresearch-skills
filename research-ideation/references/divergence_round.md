# Divergence additions (revision 9, 2026-11-22; user approved items 1-4)

Why. The user: runs keep returning the same few ideas; the frame-breaking directions (a coarse segment section from a
second encoder, a fast/slow two-stream) came from the user, not from any run; "maybe other papers have interesting
modules, but after a series of steps only the repeated part is left." Evidence in our records: run_log marks both
directions "not from an ideation run"; agents converged on one mechanism in runs 8, 10, 15, 16; the video-memory
archive holds 19 runs in ~10 families, and every run-produced family acts INSIDE the existing pathway (score, read,
re-encode, train), while the user's ideas add or rescale a pathway. Project B run 3: listing already-covered topics
raised the outside-prior share from 32% to 52% (one run).
Literature (references/provenance.md, revision 9): isolation alone is not the cause and unstructured talk makes it worse
— conformity and leader-led discussion shrink diversity (2604.18005, 2605.00914); multi-round build-on exchange and more
heterogeneous agents raise it (Ueda et al. SIGDIAL 2025 / 2507.08350; LLM Discussion, COLM 2024), while more critics
lower quality (2507.08350). So: generate apart first, then show the map of what exists and ask for the gaps; never vote,
rank each other, or run a leader.

## 1. Idea archive ({IDEA_ARCHIVE}; references/archives/<project>.md)
- One table per project: family | core mechanism in one sentence | where it acts | runs | outcome; plus a section of
  user-originated directions tagged "agents missed".
- F-1 of every run: add the families of the last run's presented cards, appendix cards and top seeds (merge by mechanism,
  not wording); add every direction the user proposed since the last run (ledger rows whose source is not an ideation
  round, the user's chat ideas, memory), tagged with origin user. If a later run produced an idea in a user-originated
  family, write the run id there (that is the evidence the skill caught up).
- Generators receive ONLY the family name + core-mechanism columns, under the heading "already explored — go elsewhere
  or say what is mechanically different"; never runs, outcomes or numbers (results anchor; the lead keeps them). It is a
  push, not a ban: an idea inside a family is allowed if it names the mechanical difference.
- Report metric (header): new-family share = presented cards + main-body seeds whose family is not in the archive / all
  of them, per round.

## 2. Raw external material (the user's material column)
The user's intuition needs outside input; agents translate pack papers back into the same few moves, so the interesting
module is lost before the report. Hence:
- Every agent that reads a paper pack (free, adjacent-field, theory, structure agent) returns FIRST, before any idea, a
  `materials` list: for each pack paper the single most unusual module or mechanism in it — paper id; one sentence copied
  verbatim from its title or abstract (≤ 40 words); in plain words what problem it solves and how it works (2 sentences);
  why it differs from what our field usually does (1 sentence); a mark on the 2-3 the agent finds most surprising.
  Material is about mechanisms; skip papers that only offer a dataset or benchmark.
- The lead adds 6-10 recent home-field papers (last ~3 months, Step-1 helper, newest first) to the material column only;
  these papers with their abstracts never go into generator briefs (home-field literature anchors generators, but it is
  exactly the outside input the user wants); the older rule that one free agent sees 8-10 recent home-field TITLES stays.
- The material column goes into the report unchanged, built by code from the agents' files: no merging, no record check,
  no premise check, no ranking, no relevance filter by the lead. Grouped by source field.
- Survival count: for each material item, the lead records whether it reached a presented card or main-body seed, and if
  not, where it was lost: never used by the agent / used, but the seed or card slid back to an existing family / merged
  into another card / record check / premise check / ranked out. Report header: "material items reaching presented ideas
  N of M; lost at: …". This says which step grinds outside ideas down; after 3 runs decide whether that step changes.

## 3. Two-round generation (F2 = round 1, F2b = round 2)
- Round 1 is F2 as before: agents generate in parallel without seeing each other.
- Lead, ≤ 10 min: group all round-1 ideas and seeds into families by mechanism; write each family as a name + one
  sentence. Anonymous: no agent name, no field, no ranking, no count of how many agents proposed it (counts cause
  conformity). Append the archive families, marked "earlier runs".
- Round 2: RESUME each round-1 agent (send it a message; it keeps its own pack, so the prior stays partitioned) with the
  family map. Each returns (a) 2 ideas outside every family on the map, each naming its nearest family and the mechanical
  difference; (b) 1 build-on: take one idea on the map that is not its own and change its scale, its structure or what it
  is applied to, keeping what made it work ("yes, and"), naming the source family. No critique of others, no voting.
- Round-2 ideas go through F3-F5 like the rest. In F5 at least one presented slot goes to a round-2 idea in a new family
  when one survives F4b; a round-2 idea whose premise cannot be checked on saved data is presented as "premise untested"
  with its smallest measurement, not ranked out by first-test pass chance.
- Cost ≈ +10-15 min.

## 4. Structure-and-scale agent (one extra generator in the default set)
- Receives: PROBLEM, hard walls, FIXED_FACTS and a block diagram of the current system at the architecture level only
  (which pathways exist, what feeds what, at what time or space granularity each works, what is stored where); no
  results. Plus a fresh 8-12-paper pack on multi-scale / hierarchical / multi-pathway designs from any field (e.g.
  multirate signal processing, hierarchical RL, two-stream networks, multiresolution analysis, memory or cache
  hierarchies), sampled each run and logged in persona_log.md. Plus the archive families.
- Returns the materials list (§2), then 4 ideas, each naming one operator, at least 3 different operators:
  change granularity (finer or coarser in time or space); add a parallel pathway that sees the input at another scale or
  through another encoder; separate one component into two that act at different times, places, conditions or levels
  (TRIZ separation); eliminate a component and let another take over its job; change what feeds what (order, topology).
- It is ONE additional agent; it adds no lens or restriction to the others (user: "想idea不要加过多限制").

## 5. User seeds
- At the Step-E checkpoint (E3, where the run already stops for the user) add one line: the user may give any half-formed
  hunches, one line each, optional. Overnight or "直接跑" runs skip it.
- Hunches are copied verbatim (code, not retyped) to one fresh seed agent with the material column and the archive
  families. Per hunch it returns 3 developments: the same direction at another scale; the opposite direction; the hunch
  combined with one material item (named). They are labelled "user seed" in the report and go through F3-F5.
- The lead never rewrites a hunch into its own terms in a brief; if it must be explained, the explanation is a separate
  line marked "lead's reading".
