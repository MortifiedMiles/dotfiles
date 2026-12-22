---
paths:
  - "**/*.py"
---

# Python

## Structure

- Nothing executes at import time. A module that another module imports must not create
  directories, write files, initialize pygame, or load weights. Put that in `main()` or
  behind `if __name__ == "__main__":`.
- Shared helpers go in their own module. If `train.py` imports a function from `main.py`,
  that function belongs in a third module both can import.
- `pathlib.Path` over `os.path`. Paths relative to the module, not the process CWD:
  `Path(__file__).resolve().parent`.

## Typing and clarity

- Type hints on every function signature, including `-> None`.
- `is True` / `is False` comparisons are a smell. Write `if done:` not `if done is True:` --
  the latter silently fails on `numpy.bool_`, which is exactly what env wrappers return.
- Constants at module level in caps. No bare numbers inside functions.

## Numerics and ML

- Set and record seeds (`random`, `numpy`, and the framework's own) whenever a result gets
  reported. An unseeded run is not a result.
- Keep the training loop separate from the evaluation loop, and from rendering.
- Never call `model.predict` inside a per-step loop when a batched call will do -- it
  dominates runtime.
- State the observation encoding in a comment or docstring where the network is built. An
  encoding helper that exists but is never called in the action path is a bug, not dead code.
- Log hyperparameters alongside results. A win rate without epsilon, gamma, and batch size
  is not reproducible.

## Dependencies

- Anything imported goes in `requirements.txt` with a pinned minor version.
- Prefer the standard library when it's genuinely sufficient.
