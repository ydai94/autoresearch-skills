# Method card (fast mode F2/F3; one per idea; plain words, no coined labels)
- name: plain descriptive phrase.
- one sentence: what the method does differently.
- source: which agent / stimulus / seed; if a combination, which existing modules and which part is new here.
- seed sentence (free-seed cards only): the seed's original inversion sentence, verbatim.
- locus: training signal / parameters / state and architecture / stored object / inference algorithm / text. A card at any
  locus names the concrete part that carries the change (which weights, which state, which stored object, which read rule,
  which written text); a card that only rewords a prompt or a loss weight is level 1 by the level definition, not by locus.
- stored: what the bounded memory holds (object, size per hour, how the bound is kept).
- written: when and how it is written during the stream (decided before the question).
- read: how the answer pass uses it.
- online-adaptation part (if any): if something adapts during the stream, WHICH parameters or state (name them), by WHICH
  online signal, WHEN (per chunk / per event / at answer time), and what the no-adaptation ablation is. "none" is a complete
  answer and costs nothing in ranking; F5 ranks by locus spread, not by whether a card trains. If a project hard wall
  requires online adaptation, that is checked under "walls", not here.
- walls: confirm each hard wall is kept; if one is bent, say how.
- why it could beat the strongest current setup (name it, e.g. window + grouped store + caption KV).
- premise (filled by the lead in F4b): the one fact the card rests on (anomaly id / ledger number / assumption); whether
  saved data can test it; the check run and its number with CI, or "premise untested" + the ≤ 2 GPU-h measurement that
  would test it; what the card predicts under the control that killed the recent pilots (other-video / shuffled).
- simplest version + step-by-step run (filled by the F4b checker, references/naive_and_trace.md; generators leave it
  blank): the simplest version the checker built, whether it was already run (ledger ids), the comparison number, the
  label (solves the difficulty / equivalent to the simplest version / not applicable), the observation premise, and the
  step-by-step verdict (runs / gaps listed / broken / unexecuted).
- first test: the smallest run that could kill it (saved data first, else ≤ {PILOT_BUDGET}); quantity, comparison,
  pre-registered kill criterion; GPU-hours estimate. Kill-rule form: an accuracy (or main-metric) floor stands on its
  own, never only inside an "A and B" conjunction; a share threshold is written next to the share expected from entry
  counts alone; the comparison names the control (other-video / shuffled / byte-matched), not only the no-method baseline.
- expected effect: size and reason; biggest risk.
- prior check (filled by the lead in F4).
