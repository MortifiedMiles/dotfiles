#!/usr/bin/env python3
"""PreToolUse hook for Bash: block irreversible or credential-leaking commands.

Catches four classes:
  1. Force-pushing (except --force-with-lease).
  2. Recursive deletion of a home directory or filesystem root.
  3. Piping a downloaded script straight into a shell.
  4. Committing or staging a file that looks like a credential.
"""
import fnmatch
import json
import re
import subprocess
import sys
from pathlib import PurePath

SECRET_PATTERNS = [
    ".env", ".env.*", "*.env",
    "client_secret*.json", "client_secrets*.json",
    "*credentials*.json",
    "service_account*.json", "service-account*.json",
    "token.json", "tokens.json", "*_token.json",
    "token.pickle", "token.pkl", "*_token.pickle", "credentials.pickle",
    "*.pem", "*.p12", "*.pfx", "*.key", "*.keystore",
    "id_rsa*", "id_ed25519*",
    ".netrc", ".pypirc", ".npmrc",
    "secrets.*", "*.secrets.*",
]
SAFE_SUFFIXES = (".example", ".sample", ".template", ".dist", ".md")


def deny(reason: str) -> None:
    json.dump(
        {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": reason,
            }
        },
        sys.stdout,
    )
    sys.exit(0)


def looks_secret(path: str) -> bool:
    name = PurePath(path).name
    if name.endswith(SAFE_SUFFIXES):
        return False
    return any(fnmatch.fnmatch(name, p) for p in SECRET_PATTERNS)


def git_lines(cwd: str, *args: str) -> list[str]:
    try:
        result = subprocess.run(
            ["git", "-C", cwd, *args],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        return [line for line in result.stdout.splitlines() if line.strip()]
    except Exception:
        return []


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return

    command = (data.get("tool_input") or {}).get("command") or ""
    cwd = data.get("cwd") or "."
    if not command:
        return

    # 1. Force push.
    if re.search(r"git\s+push\b", command) and re.search(
        r"(--force(?!-with-lease)\b|(?<![\w-])-f(?![\w-]))", command
    ):
        deny(
            "Refused: force-push rewrites published history. Use "
            "--force-with-lease, or push a new branch instead."
        )

    # 2. Recursive delete of root or a home directory.
    if re.search(
        r"\brm\b[^|;&]*\s-[a-zA-Z]*[rR][a-zA-Z]*\s*[^|;&]*"
        r"(\s/\s*$|\s/\*|\s~\s*/?\s*$|\s~/\*|\$HOME\s*/?\s*$|\$HOME/\*)",
        command,
    ):
        deny(
            "Refused: this recursively deletes a home directory or the filesystem "
            "root. Name the specific directory instead."
        )

    # 3. Remote script piped into a shell.
    if re.search(r"\b(curl|wget)\b[^|]*\|\s*(sudo\s+)?(ba|z|k|fi)?sh\b", command):
        deny(
            "Refused: piping a downloaded script into a shell executes unreviewed "
            "code. Download it, read it, then run it."
        )

    # 4. Credentials heading into a commit.
    if re.search(r"\bgit\s+commit\b", command):
        offenders = [f for f in git_lines(cwd, "diff", "--cached", "--name-only") if looks_secret(f)]
        if offenders:
            deny(
                "Refused: these staged files look like credentials -- "
                + ", ".join(offenders)
                + ". Run 'git restore --staged' on them and add them to .gitignore. "
                "Once pushed, a secret is compromised even if you delete the commit."
            )

    if re.search(r"\bgit\s+add\s+(-A\b|--all\b|-u\b|\.|\*)", command):
        offenders = [
            f for f in (line[3:] for line in git_lines(cwd, "status", "--porcelain")) if looks_secret(f)
        ]
        if offenders:
            deny(
                "Refused: a bulk 'git add' here would stage files that look like "
                "credentials -- " + ", ".join(offenders) + ". Add them to .gitignore "
                "first, or stage files by name."
            )


if __name__ == "__main__":
    main()
