
import ast
import json
import re
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src" / "Scripts"
OUTPUT = ROOT / "ETL_Documentation"

COMMON_NAMES = {"common", "utils", "utility", "utilities", "shared", "helpers"}

OPERATIONS = {
    "read": ["read", "table", "load", "jdbc"],
    "filter": ["filter", "where"],
    "select": ["select"],
    "join": ["join", "crossJoin"],
    "aggregate": ["groupBy", "agg", "sum", "count"],
    "window": ["over", "Window"],
    "write": ["write", "save", "saveAsTable", "insertInto"],
    "cache": ["cache", "persist"],
    "sql": ["sql"],
}

def safe_name(value):
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", value)

def module_name(path):
    return ".".join(path.relative_to(SOURCE).with_suffix("").parts)

def get_call_name(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        parent = get_call_name(node.value)
        return f"{parent}.{node.attr}" if parent else node.attr
    return ""

def analyze_file(path):
    try:
        source = path.read_text(encoding="utf-8")
        tree = ast.parse(source)
    except (OSError, UnicodeError, SyntaxError) as exc:
        return {
            "path": path,
            "error": str(exc),
            "imports": set(),
            "functions": [],
            "calls": set(),
            "operations": [],
            "classes": [],
        }

    imports = set()
    functions = []
    calls = set()
    operations = []
    classes = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)

        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.add(node.module)

        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            functions.append(node.name)

        elif isinstance(node, ast.ClassDef):
            classes.append(node.name)

        elif isinstance(node, ast.Call):
            name = get_call_name(node.func)
            if not name:
                continue

            calls.add(name)

            method = name.split(".")[-1]
            for category, methods in OPERATIONS.items():
                if method in methods:
                    operations.append((category, name))

    return {
        "path": path,
        "error": None,
        "imports": imports,
        "functions": sorted(set(functions)),
        "calls": calls,
        "operations": sorted(set(operations)),
        "classes": sorted(set(classes)),
    }


def build_module_index(files):
    index = {}
    for path in files:
        index[module_name(path)] = path
        if path.stem == "__init__":
            index[module_name(path).rsplit(".", 1)[0]] = path
    return index


def resolve_import(import_name, index):
    if import_name in index:
        return index[import_name]

    # Resolve imports of the form package.module.function
    parts = import_name.split(".")
    for end in range(len(parts) - 1, 0, -1):
        candidate = ".".join(parts[:end])
        if candidate in index:
            return index[candidate]

    return None


def build_dependencies(analyses, index):
    dependencies = defaultdict(set)
    reverse = defaultdict(set)

    for path, info in analyses.items():
        for imported in info["imports"]:
            target = resolve_import(imported, index)
            if target and target != path:
                dependencies[path].add(target)
                reverse[target].add(path)

    return dependencies, reverse


def find_pipeline_roots(analyses, reverse):
    common = {
        path for path in analyses
        if any(part.lower() in COMMON_NAMES
               for part in path.relative_to(SOURCE).parts[:-1])
    }

    roots = [
        path for path in analyses
        if path not in common and not reverse.get(path)
    ]

    # If every module is imported, retain non-common files as candidates.
    if not roots:
        roots = [path for path in analyses if path not in common]

    return roots


def trace_dependencies(root, dependencies):
    visited = set()
    stack = [root]

    while stack:
        current = stack.pop()
        if current in visited:
            continue

        visited.add(current)
        stack.extend(dependencies.get(current, set()) - visited)

    return visited


def mermaid_flow(root, paths, analyses, dependencies):
    lines = [
        "flowchart TD",
        '    START(["Pipeline Start"])',
    ]

    root_id = "N0"
    lines.append(f'    START --> {root_id}["{root.name}"]')

    nodes = {root: root_id}
    counter = 1

    # Show dependency modules and ETL operations.
    for path in sorted(paths, key=lambda p: str(p)):
        if path == root:
            continue

        node_id = f"N{counter}"
        counter += 1
        nodes[path] = node_id

        label = path.name.replace('"', "'")
        lines.append(f'    {node_id}["{label}"]')

    for source, targets in dependencies.items():
        if source not in nodes:
            continue
        for target in targets:
            if target in nodes:
                lines.append(f"    {nodes[source]} --> {nodes[target]}")

    operation_id = 1
    previous = root_id

    for category, call in analyses[root]["operations"]:
        node_id = f"OP{operation_id}"
        operation_id += 1
        label = f"{category}: {call}".replace('"', "'")
        lines.append(f'    {node_id}["{label}"]')
        lines.append(f"    {previous} --> {node_id}")
        previous = node_id

    lines.append(f'    {previous} --> END(["Pipeline End"])')
    return "\n".join(lines) + "\n"


def dependency_diagram(root, paths, dependencies):
    lines = ["flowchart LR"]

    for index, path in enumerate(sorted(paths, key=str)):
        node = f"D{index}"
        label = path.name.replace('"', "'")
        lines.append(f'    {node}["{label}"]')

    node_map = {
        path: f"D{i}"
        for i, path in enumerate(sorted(paths, key=str))
    }

    for source, targets in dependencies.items():
        if source not in paths:
            continue
        for target in targets:
            if target in paths:
                lines.append(f"    {node_map[source]} --> {node_map[target]}")

    return "\n".join(lines) + "\n"


def generate_documentation(root, paths, analyses, dependencies):
    relative = root.relative_to(SOURCE)
    folder = OUTPUT / relative.parent / root.stem
    folder.mkdir(parents=True, exist_ok=True)

    root_info = analyses[root]
    pipeline_files = sorted(paths, key=str)

    operations = root_info["operations"]
    imports = sorted(root_info["imports"])

    markdown = [
        f"# ETL Pipeline: {root.stem}",
        "",
        "## 1. Overview",
        f"- Source file: `{root.relative_to(ROOT)}`",
        f"- Analyzed files: {len(pipeline_files)}",
        "- Analysis type: Static Python AST analysis",
        "",
        "## 2. Python imports",
    ]

    markdown += [f"- `{item}`" for item in imports] or ["- No imports detected"]

    markdown += ["", "## 3. Functions and classes"]

    markdown += [
        f"- Function: `{item}`" for item in root_info["functions"]
    ] or ["- No functions detected"]

    markdown += [
        f"- Class: `{item}`" for item in root_info["classes"]
    ]

    markdown += ["", "## 4. Detected ETL operations"]

    markdown += [
        f"- **{category.upper()}**: `{call}`"
        for category, call in operations
    ] or ["- No recognized ETL operations detected"]

    markdown += ["", "## 5. Dependency files"]

    markdown += [
        f"- `{p.relative_to(ROOT)}`" for p in pipeline_files
    ]

    markdown += [
        "",
        "## 6. Diagrams",
        f"- Flowchart: `{root.stem}_flow.mmd`",
        f"- Dependencies: `{root.stem}_dependencies.mmd`",
        "",
        "## 7. Limitations",
        "- Static analysis does not execute ETL code.",
        "- Dynamic imports and runtime-generated calls may not be detected.",
        "- Detected operations are indicators, not proof of execution order.",
        "- Business rules require further code-level interpretation.",
    ]

    (folder / f"{root.stem}.md").write_text(
        "\n".join(markdown) + "\n", encoding="utf-8"
    )

    (folder / f"{root.stem}_flow.mmd").write_text(
        mermaid_flow(root, paths, analyses, dependencies),
        encoding="utf-8"
    )

    (folder / f"{root.stem}_dependencies.mmd").write_text(
        dependency_diagram(root, paths, dependencies),
        encoding="utf-8"
    )


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)

    files = sorted(SOURCE.rglob("*.py"))

    if not files:
        raise RuntimeError(f"No Python files found in {SOURCE}")

    analyses = {
        path: analyze_file(path)
        for path in files
    }

    index = build_module_index(files)
    dependencies, reverse = build_dependencies(analyses, index)

    roots = find_pipeline_roots(analyses, reverse)

    for root in roots:
        paths = trace_dependencies(root, dependencies)
        generate_documentation(root, paths, analyses, dependencies)

    common_files = {
        path for path in analyses
        if any(part.lower() in COMMON_NAMES
               for part in path.relative_to(SOURCE).parts[:-1])
    }

    common_lines = [
        "# Common Code Dependency Summary",
        "",
        f"Total Python files analyzed: {len(files)}",
        f"Common modules identified: {len(common_files)}",
        "",
    ]

    for path in sorted(common_files, key=str):
        users = sorted(reverse.get(path, set()), key=str)

        common_lines += [
            f"## {path.relative_to(ROOT)}",
            "",
            "Used by:",
        ]

        common_lines += [
            f"- `{user.relative_to(ROOT)}`" for user in users
        ] or ["- No direct importers detected"]

        common_lines.append("")

    common_dir = OUTPUT / "Common"
    common_dir.mkdir(parents=True, exist_ok=True)

    (common_dir / "common_dependencies.md").write_text(
        "\n".join(common_lines), encoding="utf-8"
    )

    errors = {
        str(path.relative_to(ROOT)): info["error"]
        for path, info in analyses.items()
        if info["error"]
    }

    (OUTPUT / "analysis_errors.json").write_text(
        json.dumps(errors, indent=2), encoding="utf-8"
    )

    print(f"Files analyzed: {len(files)}")
    print(f"Pipeline candidates: {len(roots)}")
    print(f"Documentation generated: {OUTPUT}")


if __name__ == "__main__":
    main()
