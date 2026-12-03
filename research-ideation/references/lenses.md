# Lens catalogue for Step 2 (pick one per generator; mix types)

## Structural-gap lenses (fill from landscape.md)
- Method transfer: a mechanism that works in setting A and has not been tried in our setting B ({PROBLEM}). State the shared structure
  and the condition under which the transfer fails.
- Contradiction: two papers report conflicting findings; propose the mechanism that resolves it.
- Untested assumption: something every method in the landscape assumes; relax it or violate it.
- Scaling regime: a regime (input length, model size, data size, budget, or a domain-specific axis) nobody has measured.
- Diagnostic: a question nobody asked whose answer changes what should be built.

## Pattern lenses (paraphrased from ResearchStudio-Idea / IdeaSpark, arXiv 2607.04439; 15 patterns mined from
## 1,947 ICLR/ICML/NeurIPS 2021–25 papers incl. rejected ones; most frequent first)
- Audit and pivot an assumption: find the load-bearing implicit assumption, weaken it and re-derive, or break it.
- Substitute the operator or representation: replace a costly operator/representation by a cheaper one that keeps the
  property that matters.
- Free a fixed component: a default choice in a staged/iterative pipeline (prior, granularity, latent space, schedule) that was
  never the real constraint becomes a design variable.
- Confound-isolating diagnostic: hold a confound fixed or vary a hidden axis so the measurement reflects the true property.
- Unify heterogeneous inputs into one space.
- Reframe as a solvable object: recast as selection, constrained optimisation, a game, or supervised relabelling.
- Manufacture the supervisory signal: create the training signal the task lacks.
- Encode structure by construction (built-in prior instead of learned).
- Prove equivalence to unify methods.
- Decompose heterogeneity for differentiated treatment.
- Decompose and delegate to solvers.
- Relax discrete search to continuous.
- Adapt by conditioning, not retraining.
- Characterise a limit, then surpass it.
- Design a property-targeting pretext objective.

Audit risk (IdeaSpark data): pairing "decompose heterogeneity" with a second constructive move (made-up supervision,
a structural prior, or a new operator) had clearly lower oral rates — two stacked un-derived choices. Not a ban; if an idea
has this shape, the judge must check which component does the work.

## Research moves (label every idea with one; from TasteGap, arXiv 2607.01233)
Human papers spread over many moves; language-model ideas cluster on "link A and B" motivations and "integrate / unify"
methods (47-64% vs 12% of human ideas), with lower specificity. Humans more often make a targeted intervention.
- Replace: swap a brittle part for one with a different principle.
- Decouple: separate two things the field treats as one (two signals, two roles of one module, two causes of one failure).
- Formalise: give a vague notion a definition or quantity that can be measured or optimised.
- Invert: reverse a default (direction of information flow, who decides, what is input vs output).
- New measurement: a quantity or control nobody reports that changes what should be built.
- New signal: a supervision or selection signal the task did not have.
- Synthesis: combine existing pieces (allowed, at most one per agent; the judge checks which piece does the work).

## Direction lenses (Step 3B; one per agent)
- Break the benchmark: the standard evaluation rewards the wrong thing or misses the case that matters; what claim becomes
  possible on the right evaluation, and what is the cheapest evidence that the current one is misleading?
- Break the claim: the field's target quantity is the wrong one (e.g. accuracy at a fixed budget vs accuracy per byte vs
  latency at a question); what paper follows from optimising the other one?
- Break the form: the method's form is taken for granted (e.g. memory = stored tokens, training = gradient steps); what if
  the thing kept is a different object (questions, programs, counts, errors, a model of the stream)?
- Break the timing: what is decided before vs after the question, once vs repeatedly, online vs in idle time.
- Phenomenon first: one anomaly from anomalies.md, taken seriously as a general law; what paper does that law make
  possible, and what is the one measurement that would establish it?
- Ten-times question: what would a 10x better result on the real problem look like, and which assumption has to go for it?
