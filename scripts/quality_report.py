"""제품 코드의 선택된 스타일·문서화·복잡도 지표를 계산한다.

외부 패키지가 필요 없다. PEP 8/257 전체 적합성이나 모든 코드 스멜을
판정하는 정적 분석기는 아니다. 전후 비교 시 같은 스크립트를 사용한다.
"""

import argparse
import ast
import json
from pathlib import Path


WRAPPERS = ("main", "graph", "repository", "search_index", "sorting")


def complexity(node):
    """함수 단위의 순환 복잡도 근사치(CC)를 계산한다."""
    decisions = (ast.If, ast.IfExp, ast.For, ast.AsyncFor, ast.While,
                 ast.ExceptHandler)
    score = 1
    for item in ast.walk(node):
        if isinstance(item, decisions):
            score += 1
        elif isinstance(item, ast.BoolOp):
            score += len(item.values) - 1
        elif isinstance(item, ast.comprehension):
            score += 1 + len(item.ifs)
    return score


def report(root):
    """src와 기존 호환 진입점에서 동일 기준의 지표를 집계한다."""
    paths = list((root / "src").rglob("*.py"))
    paths.extend(root / f"{name}.py" for name in WRAPPERS)
    summary = {
        "files": len(paths),
        "definitions": 0,
        "documented": 0,
        "missing_docs": [],
        "code_lines_over_79": [],
        "comment_doc_lines_over_72": [],
        "trailing_whitespace": [],
        "functions": [],
    }
    for path in sorted(paths):
        relative = str(path.relative_to(root))
        source = path.read_text(encoding="utf-8")
        tree = ast.parse(source)
        doc_lines = set()
        kinds = (ast.Module, ast.ClassDef, ast.FunctionDef,
                 ast.AsyncFunctionDef)
        for node in ast.walk(tree):
            if not isinstance(node, kinds):
                continue
            name = getattr(node, "name", "<module>")
            label = f"{relative}:{getattr(node, 'lineno', 1)}:{name}"
            summary["definitions"] += 1
            if ast.get_docstring(node):
                summary["documented"] += 1
                doc = node.body[0]
                doc_lines.update(range(doc.lineno, doc.end_lineno + 1))
            else:
                summary["missing_docs"].append(label)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                summary["functions"].append({
                    "name": label,
                    "cc": complexity(node),
                    "physical_lines": node.end_lineno - node.lineno + 1,
                })
        for number, line in enumerate(source.splitlines(), 1):
            label = f"{relative}:{number}"
            if line != line.rstrip():
                summary["trailing_whitespace"].append(label)
            if number in doc_lines or line.lstrip().startswith("#"):
                if len(line) > 72:
                    summary["comment_doc_lines_over_72"].append(label)
            elif len(line) > 79:
                summary["code_lines_over_79"].append(label)
    functions = summary["functions"]
    summary["max_cc"] = max(item["cc"] for item in functions)
    summary["cc_over_10"] = sum(item["cc"] > 10 for item in functions)
    summary["max_function_lines"] = max(
        item["physical_lines"] for item in functions
    )
    summary["functions_over_50_lines"] = sum(
        item["physical_lines"] > 50 for item in functions
    )
    return summary


def main():
    """대상 경로를 받아 재현 가능한 JSON 리포트를 출력한다."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "root", nargs="?", type=Path,
        default=Path(__file__).resolve().parents[1],
    )
    args = parser.parse_args()
    print(json.dumps(report(args.root), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
