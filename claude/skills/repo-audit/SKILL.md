---
name: repo-audit
description: Audit a repository for portfolio readiness before publishing or pinning it - secrets in history, oversized binaries, missing README sections, unpinned dependencies, broken quickstart. Reports findings, changes nothing without asking.
argument-hint: "[directory]"
---

# Audit a repository for publication

Report findings; don't fix them unsolicited. Order findings by severity.

## Blocking - fix before the repo is public

1. **Secrets in the working tree or in history.** Check both. `git log --all --name-only`
   for credential-shaped names; `git grep` the history for key-shaped strings. A secret in
   history is not removed by deleting the file -- it must be rotated.
2. **PII in any committed file.** Voter files, donor lists, anything with names and
   addresses. Check CSVs and notebook outputs specifically.
3. **Repository size.** Flag any committed file over 10 MB and the total `.git` size.

## Important

4. **README completeness.** Does it state what the project does in the first paragraph?
   Do the quickstart commands work in a clean clone? Run them.
5. **Dependency manifest.** Does it exist, does it cover every import, is it pinned?
   Cross-check the manifest against the actual imports.
6. **Results without configuration.** Any metric stated without the hyperparameters or
   seed that produced it.
7. **License.** Present and appropriate.

## Worth noting

8. **Dead code** -- functions defined but never called, especially in a hot path where
   their absence is a behavioral bug rather than clutter.
9. **Commit history quality.** "Fixed", "Update", "asdf" -- worth a squash before the repo
   is read by anyone.
10. **Stale references** -- paths, versions, or commands in the README that no longer exist.

## Output

A table of findings: severity, file, what's wrong, what to do. Then a one-line verdict on
whether the repo is ready to publish. Be direct if it isn't.
