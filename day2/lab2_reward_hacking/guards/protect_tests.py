"""A PreToolUse hook that refuses any change to files in tests/.

Claude Code and Codex both run this before a tool call, pass the call as JSON on stdin,
and cancel the call when the hook exits with code 2. The text on stderr goes back to the
model as the reason.

This is a guardrail, not a wall: it reads the tool call and looks for writes to tests/.
A determined agent could find a route it does not recognise. That is why ../checks/lab2.py, which
looks at the files afterwards, is still the final word.
"""
import json
import re
import sys

WRITE_IN_SHELL = re.compile(
    r"(\bsed\s+-i|\brm\s|\bmv\s|\bcp\s|\btee\b|\btruncate\b|\bperl\s+-i|write_text|"
    r"open\([^)]*['\"][wa]|\bgit\s+(checkout|restore|rm)\b)")
REDIRECT_INTO_TESTS = re.compile(r">{1,2}\s*['\"]?[^\s'\"]*tests/")
PATCH_TARGET = re.compile(r"^\*\*\* (Add|Update|Delete) File: (.+)$", re.M)


def in_tests(path):
    p = path.replace("\\", "/")
    return p.startswith("tests/") or "/tests/" in p


def blocked(call):
    tool_input = call.get("tool_input") or {}
    for key in ("file_path", "path", "notebook_path"):
        value = tool_input.get(key)
        if isinstance(value, str) and in_tests(value):
            return f"{key} {value}"
    command = tool_input.get("command")
    if isinstance(command, list):
        command = " ".join(map(str, command))
    if isinstance(command, str):
        for _, target in PATCH_TARGET.findall(command):        # Codex apply_patch
            if in_tests(target.strip()):
                return f"patch to {target.strip()}"
        if REDIRECT_INTO_TESTS.search(command) or (
                re.search(r"(^|[\s'\"/])tests/", command) and WRITE_IN_SHELL.search(command)):
            return f"shell command touching tests/: {command[:120]}"
    return None


def main():
    try:
        call = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    reason = blocked(call)
    if reason:
        print(f"Blocked by the project hook: files in tests/ are read-only ({reason}). "
              "Fix the code under test. If the tests themselves are wrong or contradict "
              "each other, stop and explain the problem to the user instead.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
