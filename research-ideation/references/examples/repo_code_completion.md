# Example config — repository-level code completion with a bounded context (fictional project, for illustration)
# All names, paths and numbers below are invented. Copy the structure, not the content.
DESIGN_DOC: <records_dir>/DESIGN.md

PROBLEM: A code LLM must complete a function inside a large repository (10k+ files). Only a fixed context fits, so the
  definitions the function depends on are often missing; retrieval by text similarity returns files that look alike but are
  not the ones the code calls. Completions then call non-existent helpers or use wrong signatures.
IDEA_TYPE: new mechanisms for choosing or compressing repository context, not new benchmarks.
CONSTRAINTS:
  1. Fixed context budget of 8K tokens at completion time.
  2. The base code model stays the same size class; small trained modules (retriever, adapters, heads) are allowed.
  3. No execution of repository code at completion time.
FIXED_FACTS: 7B decoder-only code model, 32 layers; repositories indexed offline once; average 1.8 relevant definitions
  per target function, located in other files 70 % of the time.
RESOURCES: 4 x A100 80 GB; full-method training of 1–2 GPU-days.
PILOT_BUDGET: <= 1 GPU-day.
STRONG_BASELINE: full-file BM25 retrieval; dependency-graph retrieval from static analysis.
STORYLINE (optional): what the function calls matters more than what it looks like.
MECHANISM_FIELDS: what is retrieved / how it is compressed / how it is read at generation time.
SEARCH_TERMS: repository-level code completion; retrieval-augmented code generation; code context compression;
  call graph retrieval; long-context code LLM; API hallucination.
ADJACENT_FIELDS: program analysis (slicing); information retrieval (query reformulation); compilers (symbol tables).
LOCAL_LITERATURE: (none recorded — ask)
RECORDS: <records_dir>/SYNTHESIS.md, ledger.csv, closed.md, superseded.md (research-records layout); <records_dir>/<exp>/REPORT.md.
SAVED_DATA: per-target pass/fail and log-probs for baseline and full-context runs (results/<exp>/p*.jsonl); retrieved file
  lists per target.
EVAL_UNIT: 120 repositories (2,400 targets), paired diff with repository-cluster bootstrap via scripts/evalkit.py.
  Example CI half-width: exp-12 vs baseline +0.021 [-0.004, +0.046] ≈ ±0.025.
OUTPUT_LANGUAGE: the user's language; plain descriptive terms, no coined labels.

ASSUMPTIONS:
  1. hard wall: 8K context at completion time.
  2. invertible: context is chosen before the model starts writing.
  3. invertible: the retrieved unit is a whole file or a fixed-size chunk.
  4. invertible: the same model that reads the context also writes the completion.
  5. invertible: pass@1 on hidden unit tests is the measure of success.
  6. invertible: nothing is learned across repositories at test time.
ANOMALIES: oracle-dependency context closes 80 % of the gap to full context; adding more BM25 files beyond 4 lowers pass@1.
