# Project config for research-ideation (copy to project_config.md and fill every field)
# (user) = must come from the user's own words or an existing brief; never add constraints of your own.

PROBLEM (user): one paragraph about the world — the task, why current approaches fail. Not about our method.
IDEA_TYPE (user): what kind of idea is wanted (new mechanisms / new measurements or benchmarks / new analyses / any).
CONSTRAINTS (user): hard constraints, verbatim, numbered. Only these.
FIXED_FACTS: facts any design must respect (model + architecture numbers, data format, evaluation protocol).
RESOURCES (user): compute, datasets, time budget for the full method.
PILOT_BUDGET (user): budget for the falsification pilot (default: <= 1 GPU-day on the small test server).
STRONG_BASELINE: the strongest existing method an idea must beat or be compared with.
STORYLINE (user, optional): the author's preferred paper story; generators may drop it but must say so.
MECHANISM_FIELDS: 2–4 fields every idea fills to describe its mechanism in this domain, also used to group the landscape.
  Examples — memory systems: what is stored / written / read; bias measurement: what is measured / which stimulus /
  which comparison; training methods: what is changed / which signal / what is kept frozen.
SEARCH_TERMS: core terms of the problem + alternate terminology used by other communities (6–12 phrases).
ADJACENT_FIELDS: 2–4 fields that face the same challenge in another setting (used for cross-field lenses and query family c).
LOCAL_LITERATURE: paper folders / PDFs the user keeps (read first).
DESIGN_DOC: path of the project's design document if one exists (source of truth for the fields above).
RECORDS: project files that count as prior record (results reports, synthesis/conclusions file, script folders);
  say which are ground truth and where they live (local path, server path, or artifact id).
SAVED_DATA: saved results the feasibility gate can compute on without a GPU (per-item predictions / log-probs, cached
  tensors or activations, oracle or upper-bound conditions), with paths or artifact ids. "none" is allowed but weakens the gate.
EVAL_UNIT: the unit of statistical independence and the analysis tool (e.g. "76 videos, paired cluster bootstrap via evalkit.py"),
  plus one existing paired comparison whose CI half-width gives the minimum detectable effect.
OUTPUT_LANGUAGE (user): language and style rules for the final presentation.
ASSUMPTIONS (lead drafts, user marks walls): 8–12 load-bearing assumptions of the whole project, one premise per line, each
  marked `hard wall` (user-confirmed; quote where) or `invertible`. Cover task, benchmark + metric, model, method form,
  paper claim, what counts as success; prefer the unstated ones. Free agents may invert walls (labelled); direction agents
  only invertible ones; component agents respect all walls.
MECHANISM_LOCI: what the hard walls allow to change at each locus, side by side and unweighted — parameters (and the
  label-free online signals that could drive them), states, stored objects, inference algorithm, text. Goes to all agents.
  Never state "frozen" or "must train" as a fact here; those are assumptions.
IDEA_ARCHIVE: references/archives/<project>.md — families of ideas from earlier runs plus user-originated directions
  (references/divergence_round.md §1). Generators see only family names + one-sentence mechanisms.
SYSTEM_DIAGRAM: architecture-level block diagram of the current system (pathways, what feeds what, time/space granularity,
  what is stored where; no results). Goes only to the structure-and-scale agent.
ANOMALIES: path/artifact of anomalies.md (Step 1b), numbers only.
PERSONAS: not stored here. Chosen fresh per run by references/free_track.md "Choosing personas" (same constraint,
  different means than the current method, never reused on the project) and logged in references/persona_log.md.
