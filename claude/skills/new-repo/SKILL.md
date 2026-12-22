---
name: new-repo
description: Turn a folder into a portfolio-grade repository - README, license, .gitignore, project CLAUDE.md, and a clean first commit. Use when starting a project or when an existing folder of real work has never been versioned.
argument-hint: "[directory] [one-line description]"
---

# Scaffold a portfolio-grade repository

A repository a stranger can clone, understand, and run in under five minutes. Work
through these in order; don't skip to the README.

## 1. Survey before writing

Read the actual code first. Identify the entry point, every third-party import, every
file the code reads or writes at runtime, and anything that looks like a credential or a
large binary. Do not describe the project until you have read it.

## 2. Decide what must not be committed

Write `.gitignore` before the first `git add`. Always exclude: `__pycache__/`, `.venv/`,
`node_modules/`, `.DS_Store`, `*.weights.h5` and other checkpoints over ~1 MB, `.env`,
and any credential file found in step 1. Datasets over ~10 MB are excluded and replaced
with a download script.

If a credential is already present in the working tree, say so explicitly before doing
anything else.

## 3. README

Lead with what the project does and what the result was, not with how to install it.
Sections, in this order:

- **One paragraph**: what it does, and the outcome or finding. A reader should know
  whether to care by the end of it.
- **Quickstart**: exact commands from clone to running output. Test them.
- **How it works**: the approach, the key design decisions, and why. Two to four
  paragraphs.
- **Results**: numbers, with the configuration that produced them. A metric without its
  hyperparameters is not a result.
- **Known issues and next steps**: real ones. This section is what distinguishes a repo
  from a homework dump, and reviewers read it closely.

No badges unless CI actually runs. No "TODO" placeholders left in.

## 4. Reproducibility

- `requirements.txt` with pinned minor versions, derived from the imports found in step 1,
  not guessed.
- Confirm the quickstart commands run in a clean checkout. If you could not verify a
  command, label it unverified rather than asserting it works.

## 5. Project CLAUDE.md

Short. Only what isn't inferable from the code: the entry point, the commands to run, the
non-obvious architectural decision, and the known traps.

## 6. License

MIT unless there's a reason otherwise. Coursework with a institutional policy attached
gets no license and a note explaining why.

## 7. First commit

Stage deliberately. Show the file list before committing, and flag anything surprising in
it. One commit, imperative subject, no trailing period.
