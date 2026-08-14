from __future__ import annotations

import argparse
import sys
from pathlib import Path


def python_files(target: Path) -> list[Path]:
    if target.is_file():
        return [target] if target.suffix == ".py" else []
    return sorted(
        path
        for path in target.rglob("*.py")
        if not any(
            part in {".git", ".document-lab", ".venv", "__pycache__"}
            for part in path.parts
        )
    )


def check(target: Path) -> list[str]:
    errors: list[str] = []
    for path in python_files(target):
        try:
            source = path.read_text(encoding="utf-8")
            compile(source, str(path), "exec")
        except (OSError, SyntaxError, UnicodeError) as exc:
            errors.append(f"{path}: {exc}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check Python syntax without writing bytecode files."
    )
    parser.add_argument("target", nargs="?", default=".", type=Path)
    args = parser.parse_args(argv)
    target = args.target.resolve()
    if not target.exists():
        parser.error(f"target does not exist: {target}")
    files = python_files(target)
    errors = check(target)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Checked {len(files)} Python files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
