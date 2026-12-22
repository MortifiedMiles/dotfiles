---
paths:
  - "**/*.ipynb"
---

# Notebooks

- Notebooks are for exploration and figures. Logic that other code imports belongs in a
  `.py` module. If a notebook cell is worth importing, move it.
- Clear outputs before committing. Committed outputs bloat diffs and can embed data that
  shouldn't be in the repo.
- Never load a real voter file, donor list, or any PII-bearing dataset in a notebook.
  Synthetic or pre-aggregated only.
- Restart-and-run-all must work top to bottom. Hidden state from out-of-order execution
  produces results that can't be reproduced.
- Record data provenance in the first markdown cell: source, URL, date pulled, version.
- Figures get axis labels and units. A plot going into a thesis or memo also gets a caption
  stating what the reader should take from it.
