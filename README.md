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
| [usable-information-probe](usable-information-probe/) | Pre-training feasibility check: controlled probes measure whether a representation carries target information beyond a baseline, and how much data a module needs to learn it (conditional V-information, control tasks, MDL online coding, learning curves). Includes `kernel.py`. |
| [research-records](research-records/) | Record layout for long projects: one frozen report per experiment, a `ledger.csv`, a bounded `SYNTHESIS.md`, `closed.md` and `superseded.md`. Scripts split oversized reports, check record consistency, block re-proposing closed directions (`check_loop.py`) and sum GPU hours from SLURM. |
| [result-analysis](result-analysis/) | Analysis after results land: write predictions first, then eight layers of checks (validity, paired cluster bootstrap, per-item tables, mechanism controls, representation-level probes, failure types, conclusion grading) ending with the next experiment that separates competing explanations. Optional multi-angle mode with four sub-agents. Includes `kernel.py`. |
| [experiment-unstuck](experiment-unstuck/) | Full review when results disappoint: inventory every experiment, check comparison fairness and code bugs with zero-GPU diagnostics, name the main difficulty, restate it as a cross-field problem, search other fields, and return ranked, falsifiable changes. |
| [error-discovery](error-discovery/) | Error analysis on a dataset: review UI, diverse sampling, annotation, failure-mode taxonomy. From [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) (Apache 2.0) with a local-adaptation section added. |

### Writing

| Skill | What it does |
|---|---|
| [paper-argument](paper-argument/) | Reviews the logic of empirical papers. Connects experiments to the questions they resolve, clarifies denominators, and helps distinguish findings from implications. Includes [worked examples](paper-argument/references/examples.md). |
| [paper-polish](paper-polish/) | Polishes one paper section by building a style sheet from strong papers in the target venue (LaTeX source from arXiv), then rewriting to that register and removing AI-sounding prose; checks every number and citation survives. |
| [paper-polish-fullpaper](paper-polish-fullpaper/) | Whole-paper polish: write the story spine first, one reviewer sub-agent per section (suggestions only), one integrator that accepts or rejects each suggestion against the spine, compiles, and lists changed passages. |
| [anti-defensive-writing-en](anti-defensive-writing-en/) | Rules against defensive paper writing: find the single strongest result and build the narrative around it; no experiment diaries, no volunteered weaknesses. |

A typical order: `research-records` from day one → `research-ideation` or `experiment-unstuck` when stuck →
`usable-information-probe` before training a new module → `result-analysis` after each run → the writing skills.

## Using them

Copy a skill folder into your agent's skill directory, e.g. for Claude Code:

```bash
git clone https://github.com/ydai94/autoresearch-skills
cp -r autoresearch-skills/research-ideation ~/.claude/skills/
```

For standalone writing feedback, copy `paper-argument/` into your agent's skills directory. It needs no project config. When installed alongside `paper-polish` or `paper-polish-fullpaper`, it also guides their argument review.

The skills were written for an agent harness with sub-agents and a Python kernel. Some steps call that harness's
helpers (`host.delegate` for parallel sub-agents, `host.llm` for batch model calls); in another harness, map them to its
own sub-agent and model-call tools. `kernel.py` files are plain Python helpers you can import directly. Scripts expect
`numpy`; `research-ideation/scripts/paper_search.py` uses arXiv, Hugging Face paper search and Semantic Scholar
(`S2_API_KEY` optional).

Several skills are written in Chinese with English trigger phrases; agents read both.

Each project needs a filled config (`project_config_template.md` / `config_template.md` / `configs/TEMPLATE.md`).
The bundled examples describe a fictional project. Per-project logs and idea archives
(`research-ideation/references/run_log.md`, `persona_log.md`, `archives/`) start empty and fill as you run.

## Quick checks for existing experiment records

Run from the repository root with Python 3.8+ and the standard library. Keep the three scripts
`status.py`, `check_records.py` and `check_loop.py` together if copying them to a cluster.

```sh
python3 research-records/scripts/status.py experiments
python3 research-records/scripts/status.py experiments --proposal proposal.md
python3 research-records/scripts/status.py experiments --ids expected.txt baseline.txt method.txt
```

The first command shows recorded sessions, the last three ledger entries, record integrity
and stalled directions. The second also checks a [proposal](research-records/references/loop_guard.md).
The third checks each result against the planned sample IDs. Use one unique ID per line without
a header. For repeated trials include the seed in the ID. Join by ID before paired analysis.

All three commands are read-only. A nonzero exit means a check failed. A direction block applies
to proposals in that direction at the indicated levels. It does not fail the overview.
Inspect warnings and verify live jobs, budget and permission separately. The tool never submits jobs.
Run the smoke tests with `python3 research-records/tests/test_status.py`.

## Sources

`research-ideation/references/provenance.md` lists the papers and open-source skills each step draws on (Google
Co-Scientist, AI Scientist, SciMON, ARIS, ResearchStudio-Idea/IdeaSpark, Wonder Pill, IDEAgent and others).

## License

MIT (see [LICENSE](LICENSE)), except `error-discovery/`, which keeps its original Apache License 2.0
([error-discovery/LICENSE](error-discovery/LICENSE), authors Hamel Husain and Shreya Shankar).
