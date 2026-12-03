# Feasibility gate (Step 6b) — derivation + numerical check before any GPU pilot

Why: in past runs most killed pilots failed on a link that could be checked on saved data (a proxy metric improved but the
target did not; a residual code that a CPU check had already falsified). LLM derivations are often wrong in plausible-looking ways
(missing factors, hidden assumptions), so every derivation must be checked numerically; a derivation alone passes nothing.

One sub-agent per shortlisted idea (in parallel; CPU only; ~20–40 min each). Inputs: the idea, its collision note,
{SAVED_DATA} (paths / artifact markers), {EVAL_UNIT} and the project's analysis tool, {RECORDS} synthesis file.
Output per idea, saved as `gate_<dedup_key>.md` + the scripts it ran:

1. Causal chain. Write the idea as a chain: operation M -> changes quantity Q -> changes target metric T, under condition C.
   Name each link and the evidence for it (record section, saved data, or "none").
2. Ceiling. If M worked perfectly, what is the largest gain on T? Compute it from saved data when possible (oracle choice,
   oracle routing, upper-bound condition in the records, share of errors in the failure category M addresses).
   Ceiling < 2 x the minimum detectable effect (item 5) -> FAIL (not worth a pilot), unless the idea is a measurement.
3. Derivation in a simplified model. Derive how much Q changes under M (closed form or a small simulation), state every
   assumption. Then CHECK it with a script on {SAVED_DATA} or a brute-force small instance. Mismatch -> revise or FAIL.
4. Proxy -> target link. If the pilot's evidence would be a change in Q, show on existing data that Q predicts T
   (correlation across items/conditions, or a past experiment where Q moved and T did/didn't). If Q moved before without T
   moving, the idea must say why this time differs, or FAIL.
5. Power. With {EVAL_UNIT} (e.g. cluster bootstrap over videos), estimate the minimum detectable paired difference from an existing
   paired comparison's CI half-width. Expected effect (from the idea schema) below it -> the pilot cannot decide; redesign
   (more items, a targeted subset where the mechanism should act, or a sharper mechanism-level readout) before spending GPU.
6. Opposing derivation (a separate fresh sub-agent, not the one that wrote items 1–5): argue from the architecture's equations
   and the records why M cannot produce the predicted change (e.g. an update rule that cancels the write, a normalisation that
   removes the signal, a gate whose range forbids it). Each objection must name the equation or measurement it rests on;
   item-1–5 agent answers each with a check or concedes.
Verdict: PASS (pilot as designed) / REDESIGN (what to change) / FAIL (which item). A FAIL is recorded in the report with the
script result; it is not silently dropped. Same-model derivation + review: say so in the report (no cross-model check here).

After a GPU pilot fails: before closing the idea, list >= 3 candidate causes at different levels (implementation bug; design /
evaluation choice; hypothesis wrong), rank by evidence, and test the cheapest discriminating one (use the experiment-unstuck
skill's bug checklist). Only "hypothesis wrong" with evidence closes the direction; the other two narrow the design.

## Premise-only gate (reframe and phenomenon ideas; added 2026-10-26)
Bold ideas fail the full gate by construction (no ceiling exists for a new task; the proxy link is what the paper would
establish). For them check only:
1. Premise: the one statement that must be true for the paper to exist, written as a measurable quantity.
2. Cheapest test: compute it on {SAVED_DATA} if possible (script + output); else specify the smallest new measurement
   (≤ 2 GPU-h, forward only if possible) and its pre-registered threshold.
3. Opposing view: a fresh agent states the most likely reason the premise is false and what the test would show then.
PASS = premise holds on saved data or the test is specified and discriminating; FAIL = saved data already contradicts the
premise. "Not testable cheaply" is REDESIGN (find a premise that is), not FAIL.
