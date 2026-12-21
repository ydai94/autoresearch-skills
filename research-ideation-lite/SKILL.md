---
name: research-ideation-lite
description: "One-message, cross-model idea round for limited plans: build a single paste-able request from project records, collect replies from other models, then dedupe, record-check and premise-check them. Use when the full research-ideation run is too heavy."
---

# Research ideation, lite (one message per model)

For users whose other models (GPT, Gemini, a low-tier plan) cannot run sub-agents or long sessions. The other model does one thing: read one message, answer once. Everything that needs the project's data stays with the lead and is not repeated per model.

Triggers: 缩减版想 idea, 让别的模型也出主意, 到 limit 了, 一条消息的版本, lite ideation, cross-model ideas, one-message idea request.

Use the full research-ideation skill instead when the user wants sub-agents, two rounds, paper packs or the material column.

## What is reused, never re-run per model
- Difficulty analysis (bucket table, failure cases). If the project already has one from a recent run, reuse it; otherwise do only the zero-GPU count of failures by type and by model.
- The record check and all premise checks on saved data. Only the lead has the data.
- The list of families already explored and of premises already found false.

## Step 1. Build ONE message (lead, about 15 minutes)
A single markdown file, at most about 3,000 words, self-contained, in English. Sections in this order:
1. Instructions to the answering model: one reply, no questions back, at most about 1,400 words, web optional, no invented citations (say "from background knowledge, not checked" when unsure).
2. PROBLEM in one sentence and the HARD WALLS. Only walls as constraints: no method preferences, no user judgements.
3. FIXED FACTS as plain numbers. Describe difficulties as task phenomena. Results of the project's own experiments go in as facts with numbers, without the interpretation the project gave them.
4. THE DIFFICULTY TO TARGET, with counts.
5. ALREADY EXPLORED: one line per family (archive plus the latest round). "Go elsewhere, or say what is mechanically different."
6. CHECKED ON SAVED DATA AND FOUND FALSE: one requirement sentence per killed premise.
7. WHAT TO WRITE: 6 ideas, two from each of three viewpoints (another AI subfield of the model's choice, named; theory with a checkable prediction; a new measurement in the field). Fixed lines per idea: name; one sentence; where and when; how it works within the walls; prediction that could turn out false; first test and the result that kills it; nearest explored item and the mechanical difference; source and what is new. Then two closing parts: (A) the one idea it would run first and why; (B) which fact looks most suspicious and the cheapest check for it.
Build the file by code from the project's brief files where they exist, so numbers are copied, not retyped. Deliver it as a file and say in one line that the user pastes it unchanged into each model. Do not include raw outputs of earlier agents or the lead's ranking.

## Step 2. Optional own answer
The lead may answer the same message once, inline, without sub-agents, so there is one more column. Skip it if a full run was done on the same target within the last week.

## Step 3. When replies come back (lead)
1. Keep each reply as a file, unedited, labelled by model.
2. Group all ideas into families against the explored list. Per idea: new family / inside family X (say which) / repeats a killed premise (cite the requirement).
3. Record check per surviving idea from ledger.csv, closed.md and SYNTHESIS (ids and numbers): not done / related, not done / done and failed. Run research-records' check_loop.py --proposal where the project has it; a block is a note on the card, not a silent drop.
4. Premise check on saved data for every idea that allows one (zero GPU). Write the decision rule before computing. The check annotates the card; it never removes an idea without a number.
5. Answer every model's part (B): run the cheapest check for each suspicious fact, or say why it cannot be run.
6. Present at most 5 cards in the user's language: a plain paragraph of 3-5 sentences first (what would be done, why it might work, the first test and what kills it), then the fields, the record-check line, the premise line, and which model proposed it. Add one table: ideas per model, how many were new families, how many repeated killed premises, how many survived the premise check. End with one line inviting the user to pick; no popups.

## Rules kept from the full skill
- The yardstick is pilots that passed a frozen, pre-registered criterion over pilots run, from the ledger. Report the running count in the header.
- No GPU or paid judge without asking. Zero-GPU checks on saved data run without asking.
- New test items are never hand-written by the lead or by the answering models.
- Keep each idea in its own frame; mark a card "slid back" when its first test reduces to something already run.
- A killed premise becomes one requirement sentence in the next message, in task words, without ledger ids.
- Before a pilot: preregistration, an independent review of it, then freeze.

## What is cut relative to the full skill
Sub-agents, the second round, paper packs and the material column, the tournament, fresh-agent simplest-version and step-by-step checks. If the user later wants any of them, switch to research-ideation and pass it this run's families as already explored.
