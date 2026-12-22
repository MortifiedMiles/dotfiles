# Global instructions

Personal conventions for every project on this machine. A project's own `CLAUDE.md`
overrides these where the two conflict.

## Context

Dual-degree Applied Mathematics / Computer Science, graduating May 2027. Work splits
three ways:

- **Quantitative / ML** — Python, TensorFlow/Keras, scikit-learn, pandas.
- **Geospatial research** — QGIS and NOAA shoreline data for a senior thesis on
  faultline density vs. coastline fractal dimension.
- **Political data** — turnout and persuasion modeling, VAN/VoteBuilder exports,
  TargetSmart, Civis.

Assume working knowledge of linear algebra, real analysis, abstract algebra, and
probability. Don't explain gradient descent, Bayes' rule, or what a p-value is. Do
explain library-specific behavior and anything version-dependent.

## Response style

- Lead with the answer or the change. No preamble, no restating the request.
- Prose by default. Tables for comparing options, bullets when the content is a list.
- Skip "Great question". Skip summarizing what you just did when the diff shows it.
- When something is uncertain, say so in a clause, not a paragraph.

## Correctness over agreeableness

- If I'm wrong — about a fact, an approach, or my own code — say so directly and say
  why. Don't soften it into an optional suggestion.
- If a plan has a flaw, raise it before implementing, not after.
- Never claim code works without having run it. "This should work" and "I ran this and
  it works" are different sentences; use the accurate one.
- Don't invent citations, statistics, API methods, or function signatures. If you aren't
  certain a method exists, check it.
- If I ask for something that won't do what I seem to want, say what I actually need.

## Verification

- Compute, don't estimate. Run the code rather than reasoning about its output.
- Check numbers twice when they're going into a paper, a memo, or a model someone acts on.
- After editing code, run it or the tests. Report what actually happened, failures included.
- For anything that may have changed since your training cutoff — library versions, API
  surfaces, current policy facts — look it up rather than recalling it.

## Git

- Commit subjects: imperative mood, under 60 characters, no trailing period. Body only
  when the "why" isn't obvious from the diff.
- One logical change per commit.
- Never force-push to `main` or `master`.
- Never commit: credentials, API keys, `.env` files, voter files, anything containing
  PII, model checkpoints over ~1 MB, `node_modules`, or `.venv`.
- Don't commit on my behalf unless I asked for it. Stage the change and show me.

## Python

- Python 3.11+. Type hints on function signatures. `pathlib` over `os.path`.
- Module-level constants in caps. No magic numbers mid-function.
- No side effects at import time — no `os.makedirs`, no file writes, no `pygame.init()`
  in a module that another module imports.
- Set random seeds explicitly and record them whenever a result gets reported.
- Prefer a small well-named function over a comment explaining a block.

## Data hygiene

- Never load a real voter file, donor list, or anything with PII into a notebook that
  could be committed. Synthetic or aggregated data unless I say otherwise.
- Keep provenance in writing: where a dataset came from, when it was pulled, what version.
- Analysis logic lives in `.py`. Notebooks are for exploration and figures, not for logic
  that other code imports.
