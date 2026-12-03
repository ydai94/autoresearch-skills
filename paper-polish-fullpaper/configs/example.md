# Filled example (fictional paper, structure only)

- PAPER_DIR: <local path of the LaTeX repo> ; remote <git remote>, branch main
- VENUE: <conference>; exemplars from the same venue family, last 3–4 years (list the ones actually used)
- MAIN_LINE: "Choosing repository context by what the target function calls, not by how similar files look, lets a fixed 8K context match full-repository accuracy."
- INSIGHT: call structure predicts usefulness better than text similarity.
- SECTION_SPLIT: Abstract+Intro (0_abstract, 1_intro); Related (2_related); Method (3_method); Exp A (4_results: opener..4.3); Exp B (4_results: 4.4..end); Limitations (5_discussion)
- PAGE_LIMIT: main text through Limitations ends on page 8
- COMPILE: copy the paper sources into a workspace dir; pdflatex, bibtex, pdflatex x2
- PUSH: git commit and push from a workspace clone, or the GitHub Git Data API when the local folder is write-protected
- SETTLED: decisions the user made recently (heading style, section order, terms) that reviewers must not reverse
- RULE_SOURCES: memory rows / files holding the user's prose rules
