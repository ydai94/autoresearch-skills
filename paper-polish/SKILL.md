---
name: paper-polish
description: "Polish the language of an academic paper section (abstract, introduction, related work, results, conclusion) by learning the style of strong published papers in the same field and venue, then editing the draft to match that register and to remove AI-sounding prose. Use when the user asks to polish, proofread, revise wording, improve academic English, make prose sound natural or less like AI, or says 润色, 改语言, 去AI味, 去ai味, 学习优秀论文的写法. Finds exemplar papers on the web, pulls their LaTeX source from arXiv, builds a style sheet, and checks that rewrites keep every number and citation."
---

# Paper polish: learn from exemplar papers, then remove AI tone

Goal: prose that reads like a well-edited paper in the target venue and still sounds
like the author. Exemplars supply register and paragraph structure; the author's
sentences supply content and voice. Edit the draft; never rewrite from scratch.

Helpers in `kernel.py`: `arxiv_section`, `section_text`, `strip_latex`,
`style_profile`, `compare_style`, `ai_tells`, `long_or_passive`, `copy_check`,
`content_check`.

For empirical manuscripts, read [the author’s argument preferences](../paper-argument/SKILL.md) before line editing if available. Apply them to paragraph logic and evidence first. Treat the sentence patterns below as options, especially purpose-first openers and concluding transitions.

## Workflow

1. **Scope.** Section(s), venue, paper type, subfield. Read the user's prose rules
   from project memory first.
2. **Exemplars.** 3-5 papers of the same type and venue, highly cited, preferably
   pre-2023, on arXiv. Find candidates with Semantic Scholar bulk search, which
   filters by venue and year and sorts by citations:
   `ps.s2_bulk('"in-context learning" +bias', venue='ACL,EMNLP,NAACL', year='2019-2023',
   sort='citationCount:desc', max_records=50)`; keep records whose `id` is an arXiv id
   (an `S2:` id has no arXiv source). The helper is research-ideation's
   `scripts/paper_search.py` (read it with `host.skills.read` in repl, write it to the
   workspace, load with importlib; the cell must declare credential S2_API_KEY).
   Without the key, fall back to `web_search`. Pick each exemplar for a specific move (metric definitions,
   result headings, related-work grouping, human-evaluation paragraphs).
3. **Pull sections** with `arxiv_section(id, "Introduction")`. If that fails,
   `curl -sL https://arxiv.org/pdf/<id>` and extract text with pypdfium2.
4. **Style sheet.** `compare_style(draft, exemplars)` plus the moves each exemplar
   makes per paragraph role, written as abstract patterns.
5. **Diagnose** with `ai_tells`, `long_or_passive` and the checklists below.
6. **Edit** minimally: keep every claim, number, citation and term; borrow
   structure, never phrasing (`copy_check`).
7. **Verify.** `content_check(old, new)`, compile, report changes by problem type
   with old -> new examples.

## Paragraph structure

- **Experiment and validation paragraphs:** purpose -> method -> result -> meaning.
  "To test whether X, we do Y." then the result, then what it means. Vary the
  opener across paragraphs (e.g. "We conduct a human evaluation on N items to
  check ..."). Use "we" as the subject; do not open with a bare count
  ("Twelve annotators rated ...").
- **No rebuttal tone.** Do not raise a doubt and then answer it ("..., so X may
  happen by chance. To test this, ..."), and avoid "X also holds", "still".
  Do not repeat the purpose as a tail clause after the result.
- **Results end with their meaning:** one standalone sentence with "thus" or
  "therefore" that answers the paragraph's question, not a "showing that" rider.
- **Result headings state the finding** ("Retrieval largely improves
  performance."), not the topic. Order: overall effect, when it helps, when it
  fails. Use a neutral heading when evidence is mixed.
- **Metrics:** define each quantity once, tied to the question it answers, with
  its sign or reference point; reuse the same name; add no new quantities later.
  For each check, say what a failed check implies.
- **Problem statements:** the problem in its own short sentence, then the
  reasons; the next paragraph opens with the purpose that answers it.
- **Topic sentences:** short and plain, with no contrast clause appended.

## Numbers and pointers

- No numbers in parentheses. Write them into the sentence with at / by / to /
  against / between ("improves accuracy by 3 to 5 points", "42% against 7%").
- At most one or two numbers per sentence; words for ratios when precision is not
  needed ("about ten times as often"). Secondary statistics (agreement
  coefficients, per-category breakdowns, numbers that repeat a stated pattern)
  go to tables or the appendix.
  Do not repeat a number in two paragraphs.
- Pointers use "we": "We report X in Table 5." Never "Table 5 reports ...", and no
  extra "(Table 5)" after it. Parentheses only for evidence pointers after a
  result. An appendix pointer never opens a sentence.

## Wording

- No undefined coined terms or "X, or Y for short"; describe plainly.
- Name the exact technical object (e.g. which layer's output, which model) and
  define each method variant in words when it is introduced.
- Implementation details a reader cannot use (decoding settings, prompt prefixes)
  go to the appendix. No process remarks ("we reuse the images").
- Delete sentences that repeat another section.

## AI-tone checklist

- "X rather than Y", "not X but Y", "not only ... but also".
- "that is, ..." glosses; "acts as / serves as / stands as"; use "is".
- Participial openers ("Measured on ..., the score ...").
- Staging sentences that announce structure ("Each question has its own metric.").
- "First / then / Next / Finally" on steps that are already numbered.
- Inflated tails ("which makes X a natural next step") and forced triads.
- Inflated or rare vocabulary (delve, crucial, pivotal, underscore, landscape,
  leverage, showcase, attested); stacked sentence adverbs (Notably, Moreover).
- Long nested sentences: split into short cause-then-result sentences, but do not
  over-chop; keep normal connectors.
- Signposting filler, rhetorical questions, synonym cycling, em dashes.

## House rules (override exemplar statistics)

- Formal English, one idea per sentence, concrete subject, active voice, plain
  words; no "must" for model behaviour; no vague subjectless openers.
- No defensive writing; state a scope limit once.
- Present results as an argument, not a list.
- Full model names at first mention only. Captions are short labels.
- Abstract: few numbers, no validation methods. Conclusion: no new numbers.
