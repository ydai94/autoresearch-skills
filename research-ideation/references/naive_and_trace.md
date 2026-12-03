# F4b (4)/(5): simplest-version comparison and step-by-step run (added 2026-11-13)

Source: ResearchStudio-Idea / IdeaSpark (arXiv 2607.04439; github.com/microsoft/ResearchStudio, ResearchStudio-Idea/skills/
idea_spark: design-notes "Why the naive-baseline audit exists", "The audit is evidence, not template matching", and
system-prompts/coherence_trace.txt). Their own runs found that the conference-pattern checks decided nothing and every
abandon rested on an executed trace; only those execution-based checks are taken here. Their acceptance statistics and
pattern-guided generation are NOT used (user, 2026-11-13: judging ideas by whether papers passed review is odd).

## Who runs it
1–2 fresh CPU sub-agents per run (split the cards between them), dispatched in parallel with the lead's premise checks
(1)–(3). A checker must not have written, translated or merged any card, and is not the lead. Inputs: the card markers,
{SAVED_DATA} paths, {RECORDS} (ledger.csv, SYNTHESIS.md, closed.md), the hard walls. Treat the card's "why it could beat"
and "expected effect" text as the claim under test, not as an account of where the hard part lies. Give the checker the
output_schema below. Execution beats estimation: write and RUN a short script whenever something can be computed; if
nothing can be executed, write `unexecuted` and name the smallest measurement (≤ 2 GPU-h) that would decide it.

## Per card, in this order
A. Likely-fatal step. Before checking anything, write which single step or claim is most likely broken and why; attack it
   first with an executed check.
B. Step-by-step run.
   B1 Dataflow: rewrite stored / written / read and the method sentence as numbered steps; for each, what it CONSUMES and
      PRODUCES (type, size). Findings: a step that consumes something no earlier step produces; a quantity used before it
      is defined; a circular dependency (e.g. a write rule that needs the question, which breaks "decided before the
      question"); one term with two meanings; a hard wall broken at step level.
   B2 Unnamed numbers: a threshold, budget, window or count that has no name and no selection rule is a finding (noted,
      not blocking). Named variables without a value are fine; choosing values is the experimenter's job.
   B3 Tiny instance: run the steps exactly as written on a small synthetic case or a slice of {SAVED_DATA}; report what
      comes out (e.g. does the stored object stay inside its byte budget per hour; does the read rule ever select the
      evidence; does a loop terminate; is the extra part ever active).
   B4 Break every guarantee: for each "always / exactly / cannot / by construction / unbiased / reproduces the whole
      block", construct an instance that would violate it and run it.
   B5 Arithmetic: bytes per hour against the bound, compute per step, acceptance probabilities, counts.
   Verdict: `runs` / `runs, gaps listed` / `broken` (with the executed finding).
C. Simplest-version comparison.
   C1 Build, on your own, the simplest version a competent researcher would try first for the same difficulty. Do not use
      the card's stated baseline (it may be a strawman). Typical forms: a constant instead of an input-dependent quantity
      (fixed shift, fixed share, one global setting tuned on dev); plain average, uniform or recency sampling; storing
      more of the same object; the current method with one hyperparameter changed.
   C2 Records: was the simplest version already run? Cite ledger ids and numbers (ties into F4).
   C3 Compare the card's version and the simplest version on the same saved data and the same population, with the
      control that killed recent pilots (other-video / shuffled), on the card's target bucket; numbers with CI. Where no
      saved data fits, compare on the tiny instance from B3.
   C4 Label: `solves the difficulty` (the card does something the simplest version cannot on the target bucket, shown by a
      number or by the trace) / `equivalent to the simplest version` (same output, or same number within CI, or the
      card's extra part never activates) / `not applicable` (a measurement or theory shape; say why).
   C5 Branch for the card's claim: (i) the simplest version relies on a premise that is false here — name it; (ii) the
      simplest version suffices — the card is incremental, say so plainly; (iii) the simplest version works but the field
      believes it does not — give evidence of that belief. Never reward hedging: a strong claim with stated assumptions
      ranks above a weak hedged one; a card that asserts nothing checkable is itself a finding.
   C6 Observation premise: how the inputs the method sees are selected (which entries survive, which frames are sampled,
      which questions are kept), and whether selection bias, dependence or leakage changes the card's number. Known
      slips: a number taken from the wrong population (evicted vs surviving entries); a share compared with nothing
      instead of the share expected from entry counts alone.
D. First-test form. The kill criterion names one load-bearing variable; the main-metric floor stands on its own (not only
   inside "A and B"); the control predicts the downstream outcome on the target bucket, not the variable's own value
   (tautological control: "the gate opens more on evidence moments" when the gate is computed from an evidence score);
   the control is named. Any change the checker makes is listed as "checker change to first test"; the frozen version
   (scripts/freeze_first_test.py) is the one after this step.

## Rules
- A finding blocks a card only with executed evidence (a number or a script output). A reviewer's opinion is an input,
  never a gate.
- The checker reports; it does not repair or rewrite the card. A card labelled `equivalent` or `broken` goes to the F5
  appendix with the number; its finding becomes an F-1 requirement for the next run (§E). In-place repair of a killed
  mechanism was tested by IdeaSpark (3 cases) and none survived: the repair read as confronting the obstacle while
  reproducing it.
- Same-model checker: say so in the report.

## E. From finding to requirement (used by F-1)
Turn each executed kill into one sentence in task words, without numbers or ledger ids, that a future card must satisfy
(e.g. "the weighting must depend on how well the question matches the content; a fixed shift was already tried"). It is a
requirement, not a ban; drop it when the finding no longer applies to the current diagnosis.

## Example (a memory project, theory card)
One softmax over coarse and fine groups equals a gate sigmoid(dlogZ); a generalised gate sigmoid(alpha*dlogZ + b) with
constant b is what earlier tuning runs effectively covered, so a card whose gate reduces to constant b is `equivalent to
the simplest version`; only a match-dependent alpha can give a net gain — that is the requirement carried forward.

## output_schema (per card)
{"card": str, "likely_fatal_step": str, "dataflow_findings": [str], "unnamed_numbers": [str],
 "trace_script": str (artifact marker or path), "trace_verdict": "runs|runs, gaps listed|broken|unexecuted",
 "trace_findings": [str], "simplest_version": str, "simplest_already_run": str (ledger ids or "no"),
 "comparison": str (numbers with CI, population, control), "simplest_label": "solves|equivalent|not applicable",
 "branch": "i|ii|iii|n/a", "observation_premise": str, "first_test_issues": [str],
 "checker_change_to_first_test": str or null, "requirement_if_killed": str or null}
