# autoresearch-skills

Agent skills for running an ML research project with an AI agent: getting new ideas when work is stuck, testing a
premise before spending GPU time, keeping experiment records an agent can read, analysing results, and writing the paper.
Each folder is one skill in the Agent Skills format (`SKILL.md` with YAML front matter, plus optional `references/`,
`scripts/` and `kernel.py`).

## Skills

### Research loop

| Skill | What it does |
|---|---|
| [research-ideation](research-ideation/) | Generates research ideas with parallel sub-agents (adjacent-field, theory, in-field, structure-and-scale) in two rounds; the second round sees an anonymous map of earlier ideas and must go elsewhere. Output is 4–6 method cards, each with a first test and a kill criterion, checked against the project records and against saved data before any GPU is used. Optional full run adds literature collision checks, a pairwise tournament and a feasibility gate. |
| [research-ideation-lite](research-ideation-lite/) | Light version for models or plans that cannot run sub-agents: build one self-contained message from the project records, paste it into each model, then group the replies into families, check them against the records and saved data, and present at most five cards. |
| [usable-information-probe](usable-information-probe/) | Pre-training feasibility check: controlled probes measure whether a representation carries target information beyond a baseline, and how much data a module needs to learn it (conditional V-information, control tasks, MDL online coding, learning curves). Includes `kernel.py`. |
| [research-records](research-records/) | Record layout for long projects: one frozen report per experiment, a `ledger.csv`, a bounded `SYNTHESIS.md`, `closed.md` and `superseded.md`. Scripts split oversized reports, check record consistency, block re-proposing closed directions (`check_loop.py`) and sum GPU hours from SLURM. |
| [result-analysis](result-analysis/) | Analysis after results land: write predictions first, then eight layers of checks (validity, paired cluster bootstrap, per-item tables, mechanism controls, representation-level probes, failure types, conclusion grading) ending with the next experiment that separates competing explanations. Optional multi-angle mode with four sub-agents. Includes `kernel.py`. |
| [experiment-unstuck](experiment-unstuck/) | Full review when results disappoint: inventory every experiment, check comparison fairness and code bugs with zero-GPU diagnostics, name the main difficulty, restate it as a cross-field problem, search other fields, and return ranked, falsifiable changes. |
| [blind-paper-review](blind-paper-review/) | Outside view before writing or submitting: three independent reviewers (venue reviewer, strongest-paper finder, field sceptic with web search) see only frozen reports and tables, never the authors' framing. Their texts go to the user unedited, followed by a comparison with the current plan. Includes example prompts. |
| [error-discovery](error-discovery/) | Error analysis on a dataset: review UI, diverse sampling, annotation, failure-mode taxonomy. From [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) (Apache 2.0) with a local-adaptation section added. |

### Writing

| Skill | What it does |
|---|---|
| [paper-polish](paper-polish/) | Polishes one paper section by building a style sheet from strong papers in the target venue (LaTeX source from arXiv), then rewriting to that register and removing AI-sounding prose; checks every number and citation survives. |
| [paper-polish-fullpaper](paper-polish-fullpaper/) | Whole-paper polish: write the story spine first, one reviewer sub-agent per section (suggestions only), one integrator that accepts or rejects each suggestion against the spine, compiles, and lists changed passages. |
| [anti-defensive-writing-en](anti-defensive-writing-en/) | Rules against defensive paper writing: find the single strongest result and build the narrative around it; no experiment diaries, no volunteered weaknesses. |

A typical order: `research-records` from day one → `research-ideation` or `experiment-unstuck` when stuck →
`usable-information-probe` before training a new module → `result-analysis` after each run → `blind-paper-review` before
fixing the paper's main claim → the writing skills.

## Using them

Copy a skill folder into your agent's skill directory, e.g. for Claude Code:

```bash
git clone https://github.com/ydai94/autoresearch-skills
cp -r autoresearch-skills/research-ideation ~/.claude/skills/
```

The skills were written for an agent harness with sub-agents and a Python kernel. Some steps call that harness's
helpers (`host.delegate` for parallel sub-agents, `host.llm` for batch model calls); in another harness, map them to its
own sub-agent and model-call tools. `kernel.py` files are plain Python helpers you can import directly. Scripts expect
`numpy`; `research-ideation/scripts/paper_search.py` uses arXiv, Hugging Face paper search and Semantic Scholar
(`S2_API_KEY` optional).

Several skills are written in Chinese with English trigger phrases; agents read both.

Each project needs a filled config (`project_config_template.md` / `config_template.md` / `configs/TEMPLATE.md`).
The bundled examples describe a fictional project. Per-project logs and idea archives
(`research-ideation/references/run_log.md`, `persona_log.md`, `archives/`) start empty and fill as you run.

## Sources

`research-ideation/references/provenance.md` lists the papers and open-source skills each step draws on (Google
Co-Scientist, AI Scientist, SciMON, ARIS, ResearchStudio-Idea/IdeaSpark, Wonder Pill, IDEAgent and others).

## License

MIT (see [LICENSE](LICENSE)), except `error-discovery/`, which keeps its original Apache License 2.0
([error-discovery/LICENSE](error-discovery/LICENSE), authors Hamel Husain and Shreya Shankar).
