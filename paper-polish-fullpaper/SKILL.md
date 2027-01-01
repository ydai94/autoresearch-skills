---
name: paper-polish-fullpaper
description: "Whole-paper polish with sub-agents organised around ONE story line: write the story spine first, build an exemplar style sheet from strong venue papers, give the spine to one reviewer agent per section (suggestions only), then one integrator accepts/rejects every suggestion against the spine, edits, compiles and lists the changed passages for user review before pushing. Use when the user asks to polish / revise the whole paper, says 整体polish, 全文润色, 每个section分一个agent, or wants several sections improved consistently. For a single paragraph or section use paper-polish instead."
---

# Whole-paper polish along one story line

Project-agnostic. Fill a config (`configs/TEMPLATE.md`; filled example `configs/example.md`) and refer to its fields as {FIELD}. The per-sentence method (exemplars, checklists, `content_check`, `ai_tells`, `copy_check`) lives in the `paper-polish` skill; every sub-agent loads it.

For empirical manuscripts, read [the author’s argument preferences](../paper-argument/SKILL.md) if available. Include them in the writing rules. At integration, read paragraph openings in sequence and check what each experiment resolves. Keep the author’s approved structure and necessary evidence in scope.

## Core rule (user lesson)

The story line comes FIRST and is handed to EVERY sub-agent. Reviewers that see only their own section optimise it locally (more numbers, more hedges, repeated claims). The spine tells each reviewer what job its section does, what claim it must leave, and what it must not repeat. The integrator then judges every suggestion against the same spine.

## Workflow

1. **Config and snapshot (lead).**
   - Fill the config: {PAPER_DIR}, {VENUE}, {MAIN_LINE}, {INSIGHT}, {SECTION_SPLIT}, {PAGE_LIMIT}, {COMPILE}, {PUSH}, {SETTLED}.
   - Check that remote head == local before starting (the user may have edited on Overleaf).
   - Save three artifacts: a text-only source tarball (reviewers), a full tarball with figures (integrator compiles), the current PDF.
   - Collect the user's writing rules into `writing_rules.md`: `host.query("select id, body from memories where ...")` over prose/structure rules (search_memory for 'paper writing rule', 'paragraph opener', 'wording'), plus rules stated in this session and the {SETTLED} list. Save as an artifact.
2. **Story spine (lead, or one agent; ~1 page) — before any review.**
   - Main line {MAIN_LINE} and insight {INSIGHT}, verbatim from the user.
   - For each section/subsection: its one job on the line, the one claim the reader leaves with, the hand-over sentence to the next section.
   - Term table: one name per quantity (e.g. 'response size' for M), used everywhere.
   - Number placement: which headline numbers appear where; nothing repeated across abstract / intro / results / conclusion except the abstract headline.
   - Show the spine to the user in a few lines and proceed unless they object (the main line is theirs).
3. **Exemplars (one agent, parallel with step 2).** 5-7 highly cited {VENUE}-family papers close in topic AND in paper type (e.g. a measurement/diagnostic paper if ours is one), pulled from arXiv source. Output `style_sheet.md` (per section role: paragraph order, opener style, how numbers and pointers are stated, headings; abstract patterns, no copied phrasing; compare_style statistics table; mismatch list for our draft; user rule wins on conflict) and `exemplar_sections.md`. Took ~25 min last time.
4. **Section reviewers (parallel, one per section in {SECTION_SPLIT}; split a long results section in two).** Each gets: spine, style sheet, exemplar texts, rules, full PDF, text tarball. SUGGESTIONS ONLY. Output `suggestions_<SECTION>.md`: diagnosis tied to the spine; priority-ordered items with location, OLD (verbatim, copied by code), NEW (full LaTeX), one-line reason; cross-section notes; net length. Constraints in the task: keep numbers/citations/labels, length-neutral or shorter under {PAGE_LIMIT}, do not reverse {SETTLED}. ~15 min.
5. **Integrator (one agent).** Re-reads the spine, writes `decisions.md` (one row per suggestion: Accept / Accept-modified / Reject + reason citing the spine or a rule; resolve conflicts between reviewers; its own transition/term edits as 'integrator' rows). Rejects: result listing that does not advance the line, duplication across sections, reversal of {SETTLED}, defensive text, unneeded length. Edits main text; appendix only for consistency or receiving moved content. Runs content_check per file (justify every dropped/added number or citation), ai_tells, copy_check. Compiles with {COMPILE}: 0 errors, no undefined refs, main text within {PAGE_LIMIT}. Outputs: story_spine.md (final), decisions.md, changes.md (OLD -> NEW verbatim per section), polished sec tarball, PDF.
6. **Lead audit and delivery.**
   - Read deviations of every child; spot-check 3-5 changes against the source (no full re-verification).
   - Send the user: the spine, the decisions summary (counts + notable rejections), and changes.md link; the user reviews.
   - Apply the polished files to {PAPER_DIR} only after the user agrees; re-check remote head has not moved; push with {PUSH}; compile once more.

## Task-writing notes for the lead

- Put hard requirements in each `task` (outputs, page budget, settled decisions), not in context_summary.
- Hand files down as `{{artifact:VERSION_ID}}` markers; sub-agents may not see host folders.
- Use `wait=False` for the integrator so the lead can keep working; collect when it lands.
- Do not let sub-agents push or edit the user's repo.
- Report to the user in their language; send each summary once.
