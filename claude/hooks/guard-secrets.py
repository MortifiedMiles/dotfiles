#!/usr/bin/env python3
"""PreToolUse hook: refuse file-tool access to credential-shaped paths.

Reads the hook payload on stdin. Emits a deny decision when the target path looks
like a credential. Silence means "no decision" -- the normal permission flow applies.
"""
import fnmatch
import json
import sys
from pathlib import PurePath

# Files whose *name* matches any of these are refused.
BLOCKED_NAMES = [
    ".env", ".env.*", "*.env",
    "client_secret*.json", "client_secrets*.json",
    "*credentials*.json",
    "service_account*.json", "service-account*.json",
    "token.json", "tokens.json", "*_token.json",
    "token.pickle", "token.pkl", "*_token.pickle", "credentials.pickle",
    "*access_token*", "*refresh_token*",
    "*.pem", "*.p12", "*.pfx", "*.key", "*.keystore",
    "id_rsa*", "id_ed25519*", "id_ecdsa*", "id_dsa*",
    ".netrc", ".pypirc", ".npmrc", ".dockercfg",
    "secrets.*", "*.secrets.*", "secrets.json", "secrets.yaml", "secrets.yml",
]

# Any path passing through one of these directories is refused.
BLOCKED_DIRS = {".ssh", ".aws", ".gnupg", ".password-store"}

# Placeholder files are safe and belong in repos.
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


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return  # Malformed payload: defer to the normal permission flow.

    tool_input = data.get("tool_input") or {}
    raw = (
        tool_input.get("file_path")
        or tool_input.get("notebook_path")
        or tool_input.get("path")
        or ""
    )
    if not raw:
        return

    path = PurePath(raw)
    name = path.name

    if name.endswith(SAFE_SUFFIXES):
        return

    for blocked_dir in BLOCKED_DIRS:
        if blocked_dir in path.parts:
            deny(
                f"Refused: {raw} is inside {blocked_dir}/, which holds private keys and "
                f"credentials. Nothing under it should reach a model context or a commit."
            )

    for pattern in BLOCKED_NAMES:
        if fnmatch.fnmatch(name, pattern):
            deny(
                f"Refused: '{name}' matches the credential pattern '{pattern}'. If this "
                f"file is genuinely not a secret, rename it or add an explicit allow rule "
                f"in settings.json -- don't disable the hook."
            )


if __name__ == "__main__":
    main()
