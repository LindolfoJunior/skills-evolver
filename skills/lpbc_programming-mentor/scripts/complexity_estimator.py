#!/usr/bin/env python3
"""Estimate the time and space complexity of Python functions.

A teaching aid for algorithm-practice and interview-prep sessions: rather than trusting a
single read of a learner's code, this walks the AST to flag loop nesting depth, recursion,
and a few known-complexity operations (sorting, dict/set membership, linear search), and
turns those signals into a rough Big-O estimate plus a short list of suggestions.

This is deliberately conservative and heuristic, not a formal complexity prover — treat its
output as a conversation starter with the learner, not a verdict. It only understands
Python; for other languages, reason about complexity directly instead.

Usage:
    python complexity_estimator.py <file.py>
    python complexity_estimator.py <file.py> --function my_func
    python complexity_estimator.py <file.py> --format json
"""

from __future__ import annotations

import argparse
import ast
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class FunctionEstimate:
    name: str
    line: int
    time_complexity: str = "O(1)"
    space_complexity: str = "O(1)"
    is_recursive: bool = False
    max_loop_depth: int = 0
    notable_operations: list[str] = field(default_factory=list)
    suggestions: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "line": self.line,
            "time_complexity": self.time_complexity,
            "space_complexity": self.space_complexity,
            "is_recursive": self.is_recursive,
            "max_loop_depth": self.max_loop_depth,
            "notable_operations": self.notable_operations,
            "suggestions": self.suggestions,
        }


def _max_loop_depth(node: ast.AST) -> int:
    """Return the deepest nesting of for/while loops directly inside this node,
    without descending into nested function definitions (those get analyzed on
    their own when the visitor reaches them)."""

    def depth_at(n: ast.AST) -> int:
        best = 0
        for child in ast.iter_child_nodes(n):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
                continue
            if isinstance(child, (ast.For, ast.While)):
                best = max(best, 1 + depth_at(child))
            else:
                best = max(best, depth_at(child))
        return best

    return depth_at(node)


def _count_self_calls(node: ast.FunctionDef, name: str) -> int:
    count = 0
    for child in ast.walk(node):
        if isinstance(child, ast.Call) and isinstance(child.func, ast.Name):
            if child.func.id == name:
                count += 1
    return count


def _recursion_time_estimate(call_count: int) -> str:
    if call_count <= 0:
        return "O(1)"
    if call_count == 1:
        return "O(n) [linear recursion]"
    return "O(2^n) [branching recursion — check for memoization]"


def _detect_operations(node: ast.FunctionDef) -> list[str]:
    ops: list[str] = []
    for child in ast.walk(node):
        if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)) and child is not node:
            continue
        if isinstance(child, ast.Call):
            func = child.func
            if isinstance(func, ast.Attribute) and func.attr == "sort":
                ops.append(f"line {child.lineno}: list.sort() -> O(n log n)")
            elif isinstance(func, ast.Name) and func.id in ("sorted",):
                ops.append(f"line {child.lineno}: sorted() -> O(n log n)")
        if isinstance(child, ast.Compare):
            if any(isinstance(op, (ast.In, ast.NotIn)) for op in child.ops):
                ops.append(
                    f"line {child.lineno}: membership check ('in') — "
                    "O(1) average on set/dict, O(n) on list/tuple"
                )
    return ops


def _has_growing_structure(node: ast.FunctionDef) -> bool:
    for child in ast.walk(node):
        if isinstance(child, (ast.ListComp, ast.DictComp, ast.SetComp)):
            return True
        if isinstance(child, ast.Call) and isinstance(child.func, ast.Attribute):
            if child.func.attr in ("append", "extend", "add", "update"):
                return True
    return False


def estimate_function(node: ast.FunctionDef) -> FunctionEstimate:
    estimate = FunctionEstimate(name=node.name, line=node.lineno)

    self_calls = _count_self_calls(node, node.name)
    estimate.is_recursive = self_calls > 0

    if estimate.is_recursive:
        estimate.time_complexity = _recursion_time_estimate(self_calls)
        estimate.suggestions.append(
            "Recursive — ask the learner whether subproblems repeat "
            "(candidate for memoization) or whether an iterative rewrite "
            "would avoid the call-stack overhead entirely."
        )
        estimate.space_complexity = "O(depth) — recursion call stack"
    else:
        depth = _max_loop_depth(node)
        estimate.max_loop_depth = depth
        if depth == 0:
            estimate.time_complexity = "O(1)"
        elif depth == 1:
            estimate.time_complexity = "O(n)"
        elif depth == 2:
            estimate.time_complexity = "O(n^2)"
            estimate.suggestions.append(
                "Nested loop — ask whether a hash map/set lookup could "
                "replace the inner loop's linear scan."
            )
        else:
            estimate.time_complexity = f"O(n^{depth})"
            estimate.suggestions.append(
                f"{depth} levels of nested loops — worth questioning whether "
                "all of this nesting is necessary before assuming it's correct."
            )

        if _has_growing_structure(node):
            estimate.space_complexity = "O(n) — builds a growing list/dict/set"
        else:
            estimate.space_complexity = "O(1)"

    estimate.notable_operations = _detect_operations(node)
    for op in estimate.notable_operations:
        if "log n" in op and estimate.time_complexity == "O(n)":
            # A single sort dominates a single linear pass.
            estimate.time_complexity = "O(n log n)"

    return estimate


def collect_functions(tree: ast.AST, only: str | None) -> list[ast.FunctionDef]:
    functions = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            if only is None or node.name == only:
                functions.append(node)
    return functions


def render_text(estimates: list[FunctionEstimate]) -> str:
    lines = ["=" * 60, "COMPLEXITY ESTIMATE (heuristic — discuss, don't just trust)", "=" * 60, ""]
    for est in estimates:
        lines.append(f"Function: {est.name} (line {est.line})")
        lines.append(f"  Time complexity:  {est.time_complexity}")
        lines.append(f"  Space complexity: {est.space_complexity}")
        if est.is_recursive:
            lines.append("  Recursive: yes")
        else:
            lines.append(f"  Max loop nesting: {est.max_loop_depth}")
        if est.notable_operations:
            lines.append("  Notable operations:")
            for op in est.notable_operations:
                lines.append(f"    - {op}")
        if est.suggestions:
            lines.append("  Discuss with the learner:")
            for suggestion in est.suggestions:
                lines.append(f"    -> {suggestion}")
        lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="Path to a Python file to analyze")
    parser.add_argument("--function", help="Only analyze this function name")
    parser.add_argument(
        "--format", choices=["text", "json"], default="text", help="Output format"
    )
    args = parser.parse_args(argv)

    path = Path(args.file)
    if not path.is_file():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 1

    source = path.read_text(encoding="utf-8")
    try:
        tree = ast.parse(source, filename=str(path))
    except SyntaxError as exc:
        print(f"Error: could not parse {path}: {exc}", file=sys.stderr)
        return 1

    functions = collect_functions(tree, args.function)
    if not functions:
        target = f"function '{args.function}'" if args.function else "any functions"
        print(f"Error: found no {target} in {path}", file=sys.stderr)
        return 1

    estimates = [estimate_function(fn) for fn in functions]

    if args.format == "json":
        print(json.dumps([e.to_dict() for e in estimates], indent=2))
    else:
        print(render_text(estimates))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
