"""Check test files against this repo's conventions (no AI, just rules).

Used two ways:
  1. As a Claude Code PostToolUse hook: reads the tool call as JSON on stdin,
     checks the edited file, and reports problems back to Claude.
  2. From the command line or CI:  python tools/check_test_conventions.py tests/
     Exits 1 if any file breaks a rule.

Rules (from CLAUDE.md):
  - every test function carries a TC-ID (TC-123) in its docstring or a comment
  - no time.sleep in tests
  - every xfail uses strict=True and a reason that starts with BUG-xxx,
    and that bug file exists in bugs/
"""
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TC_ID = re.compile(r"\bTC-\d{3}\b")
BUG_ID = re.compile(r"^(BUG-\d{3})\b")


def is_test_file(path: Path) -> bool:
    return path.suffix == ".py" and path.name.startswith("test_")


def xfail_problems(func: ast.FunctionDef) -> list[str]:
    problems = []
    for dec in func.decorator_list:
        call = dec if isinstance(dec, ast.Call) else None
        name = ast.unparse(call.func if call else dec)
        if not name.endswith("xfail"):
            continue
        kwargs = {k.arg: k.value for k in (call.keywords if call else [])}
        strict = kwargs.get("strict")
        if not (isinstance(strict, ast.Constant) and strict.value is True):
            problems.append("xfail without strict=True")
        reason = kwargs.get("reason")
        text = reason.value if isinstance(reason, ast.Constant) and isinstance(reason.value, str) else ""
        match = BUG_ID.match(text)
        if not match:
            problems.append('xfail reason must start with a bug ID, e.g. "BUG-001: ..."')
        elif not list((ROOT / "bugs").glob(f"{match.group(1)}-*.md")):
            problems.append(f"{match.group(1)} has no file in bugs/")
    return problems


def check_file(path: Path) -> list[str]:
    source = path.read_text(encoding="utf-8")
    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        return [f"{path.name}:{exc.lineno}: syntax error: {exc.msg}"]
    problems = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and ast.unparse(node.func) in ("time.sleep", "sleep"):
            problems.append(f"{path.name}:{node.lineno}: time.sleep found; use waits or expect()")
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test_"):
            body = ast.get_source_segment(source, node) or ""
            if not TC_ID.search(body):
                problems.append(f"{path.name}:{node.lineno}: {node.name} has no TC-ID")
            for p in xfail_problems(node):
                problems.append(f"{path.name}:{node.lineno}: {node.name}: {p}")
    return problems


def as_hook() -> None:
    call = json.load(sys.stdin)
    file_path = call.get("tool_input", {}).get("file_path", "")
    path = Path(file_path)
    if not file_path or not is_test_file(path) or not path.exists():
        return  # not a test file: say nothing
    problems = check_file(path)
    if problems:
        print(json.dumps({
            "decision": "block",
            "reason": "Test conventions check failed. Fix these before moving on:\n- "
                      + "\n- ".join(problems),
        }))


def as_cli(targets: list[str]) -> int:
    files = []
    for t in targets:
        p = Path(t)
        files += sorted(p.rglob("test_*.py")) if p.is_dir() else [p]
    problems = [msg for f in files for msg in check_file(f)]
    for msg in problems:
        print(msg)
    print(f"{len(files)} files checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(as_cli(sys.argv[1:]))
    as_hook()
