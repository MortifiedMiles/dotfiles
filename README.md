# dotfiles

Version-controlled Claude Code configuration. Clone, run `./install.sh`, and a new machine
behaves like the old one.

```bash
git clone https://github.com/MortifiedMiles/dotfiles.git ~/dotfiles
cd ~/dotfiles && ./install.sh
```

## Why a repository instead of editing `~/.claude` directly

`~/.claude` holds configuration and session data in the same tree. Editing it in place
means the parts worth keeping aren't diffable, aren't backed up, and don't survive a new
laptop. Keeping the authored files here and symlinking them in separates the two: this
repository is reviewable history, `~/.claude` stays the runtime directory.

`install.sh` links files individually rather than linking whole directories, so skills and
plugins synced from claude.ai continue to land in `~/.claude/skills/` alongside these
without either clobbering the other.

## Layout

```
claude/
├── CLAUDE.md          Instructions loaded in every session on this machine
├── settings.json      Permissions, hooks, environment
├── rules/             Path-scoped instructions, loaded only for matching files
├── skills/            Procedures invoked by name or matched to a task
├── agents/            Subagents with their own context and tool access
└── hooks/             Scripts that run at tool-call boundaries
```

### Layering

Four mechanisms, chosen by how often the guidance is needed:

| Mechanism | Loads | Holds |
| --- | --- | --- |
| `CLAUDE.md` | Every session | Conventions that apply everywhere |
| `rules/*.md` | When a matching file is touched | Language- and domain-specific standards |
| `skills/` | When invoked or matched | Multi-step procedures |
| `hooks/` | At every matching tool call | Enforcement, not guidance |

The distinction that matters: `CLAUDE.md` and `rules/` are *context* — read and usually
followed. `hooks/` are *enforced* — they run whether or not the model agrees. Anything that
must not happen belongs in a hook. Keeping path-scoped guidance in `rules/` rather than one
large `CLAUDE.md` also keeps it out of context until a matching file is actually opened.

## Hooks

| Hook | Event | Does |
| --- | --- | --- |
| `guard-secrets.py` | `PreToolUse` on file tools | Refuses reads and writes of credential-shaped paths — `.env`, `client_secret*.json`, `*.pem`, anything under `.ssh/`. Placeholder files (`.env.example`) pass. |
| `guard-bash.py` | `PreToolUse` on `Bash` | Refuses force-pushes, recursive deletion of `~` or `/`, piping a downloaded script into a shell, and any `git commit` or bulk `git add` that would stage a credential. |
| `format-python.sh` | `PostToolUse` on edits | Runs `ruff format` and `ruff check --fix` on edited Python. Asynchronous; never blocks. |

The commit guard is the one that earns its place. A `.gitignore` entry only helps if it was
written before the mistake; this checks the index at the moment of commit, which is the last
point where a secret is still private. Once a credential is pushed it is compromised whether
or not the commit is later removed — the only remedy is rotation.

Both Python hooks accept the hook payload on stdin and emit a `permissionDecision` of
`deny` with a reason, or stay silent to defer to the normal permission flow. They degrade
safely: a malformed payload defers rather than blocking.

### Testing a hook

```bash
printf '%s' '{"tool_name":"Read","tool_input":{"file_path":"/x/client_secret.json"}}' \
  | claude/hooks/guard-secrets.py
```

Silence means allowed. JSON on stdout means refused, and the `permissionDecisionReason`
field says why.

## Subagents

- **`code-reviewer`** — reviews a change for defects that alter behavior, not style. Required
  to state a concrete failure scenario for each finding, which makes a clean review a usable
  result rather than an empty one.
- **`claim-checker`** — verifies every factual and numeric claim in a document against its
  sources, classifying each as supported, unsupported, contradicted, overstated, or
  uncheckable. Written for policy memos and thesis drafts, where a wrong denominator is
  expensive.

## Skills

- **`new-repo`** — turns a folder of real work into a publishable repository. Deliberately
  orders surveying the code and deciding what must not be committed *before* writing the
  README, because the reverse order produces a polished README describing something that
  doesn't run.
- **`repo-audit`** — pre-publication audit: secrets in working tree and history, PII in
  committed data, oversized binaries, unpinned dependencies, a quickstart that doesn't work.

## Verifying an install

```
/status        # confirms settings.json loaded, and from where
/context all   # lists memory files currently in context
claude doctor  # reports rejected settings entries and malformed hooks
```

A malformed hook or permission rule is *skipped silently* while the rest of the file stays
in effect, so `claude doctor` is the only reliable confirmation that everything parsed.
