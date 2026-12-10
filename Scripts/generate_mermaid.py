import ast
import sys
from pathlib import Path

DIAGRAM_TYPES = [
    "flowchart",
    "class_diagram",
    "sequence_diagram",
    "state_diagram",
    "er_diagram",
    "architecture_diagram",
    "mindmap",
    "block_diagram",
]


def safe_id(name: str) -> str:
    return "".join(ch if ch.isalnum() or ch == "_" else "_" for ch in name)


def index_common_functions(common_dir: Path | None) -> dict[str, str]:
    index: dict[str, str] = {}
    if not common_dir or not common_dir.exists():
        return index

    for py_file in sorted(common_dir.rglob("*.py")):
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                index[node.name] = py_file.stem
    return index


def find_called_names(node: ast.AST) -> list[str]:
    called: list[str] = []
    for child in ast.walk(node):
        if isinstance(child, ast.Call):
            if isinstance(child.func, ast.Name):
                called.append(child.func.id)
            elif isinstance(child.func, ast.Attribute):
                called.append(child.func.attr)
    return called


def build_diagram(
    diagram_type: str,
    source_path: Path,
    tree: ast.AST,
    common_index: dict[str, str],
) -> str:
    stem = safe_id(source_path.stem)
    classes = [n for n in tree.body if isinstance(n, ast.ClassDef)]
    funcs = [
        n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
    ]

    if diagram_type == "flowchart":
        lines = ["flowchart TD", f'    start_{stem}["{source_path.name}"]']
        for fn in funcs:
            fid = safe_id(f"fn_{fn.name}")
            lines.append(f'    {fid}["{fn.name}()"]')
            lines.append(f"    start_{stem} --> {fid}")

            for callee in find_called_names(fn):
                if callee in common_index:
                    common_mod = safe_id(common_index[callee])
                    common_node = safe_id(f"common_{common_mod}_{callee}")
                    lines.append(
                        f'    {common_node}[/"common/{common_index[callee]}.py :: {callee}()"\\]'
                    )
                    lines.append(f"    {fid} --> {common_node}")
        return "\n".join(lines) + "\n"

    if diagram_type == "class_diagram":
        lines = ["classDiagram"]
        for cls in classes:
            lines.append(f"    class {safe_id(cls.name)} {{")
            for item in cls.body:
                if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    lines.append(f"        +{item.name}()")
            lines.append("    }")
        return "\n".join(lines) + "\n"

    if diagram_type == "sequence_diagram":
        lines = [
            "sequenceDiagram",
            f"    participant Script as {source_path.name}",
            "    participant Common as common/",
        ]
        for fn in funcs:
            fn_actor = safe_id(fn.name)
            lines.append(f"    participant {fn_actor} as {fn.name}()")
            lines.append(f"    Script->>{fn_actor}: call")
            for callee in find_called_names(fn):
                if callee in common_index:
                    lines.append(
                        f"    {fn_actor}->>Common: {common_index[callee]}.{callee}()"
                    )
        return "\n".join(lines) + "\n"

    if diagram_type == "state_diagram":
        lines = ["stateDiagram-v2", f"    [*] --> {stem}_init"]
        prev = f"{stem}_init"
        for fn in funcs:
            curr = safe_id(f"state_{fn.name}")
            lines.append(f"    {prev} --> {curr} : {fn.name}")
            prev = curr
        lines.append(f"    {prev} --> [*]")
        return "\n".join(lines) + "\n"

    if diagram_type == "er_diagram":
        entity = safe_id(f"{stem}_module")
        lines = [
            "erDiagram",
            f"    {entity} {{",
            "        string script_name",
            "        int function_count",
            "    }",
        ]
        referenced_common = sorted(
            {
                common_index[c]
                for fn in funcs
                for c in find_called_names(fn)
                if c in common_index
            }
        )
        for mod in referenced_common:
            mod_entity = safe_id(f"common_{mod}")
            lines.append(f"    {mod_entity} {{")
            lines.append("        string common_module")
            lines.append("    }")
            lines.append(f"    {entity} ||--o{{ {mod_entity} : uses")
        return "\n".join(lines) + "\n"

    if diagram_type == "architecture_diagram":
        lines = [
            "architecture-beta",
            f"    group {stem}[{source_path.name}]",
            f"    service mod_{stem}(server)[{source_path.stem}] in {stem}",
        ]
        referenced_common = sorted(
            {
                common_index[c]
                for fn in funcs
                for c in find_called_names(fn)
                if c in common_index
            }
        )
        if referenced_common:
            lines.append("    group common_grp[common]")
            for mod in referenced_common:
                lines.append(
                    f"    service c_{safe_id(mod)}(database)[{mod}.py] in common_grp"
                )
                lines.append(f"    mod_{stem}:R --> L:c_{safe_id(mod)}")
        return "\n".join(lines) + "\n"

    if diagram_type == "mindmap":
        lines = ["mindmap", f"  root(({source_path.name}))"]
        for cls in classes:
            lines.append(f"    {cls.name}")
        for fn in funcs:
            lines.append(f"      {fn.name}()")
        return "\n".join(lines) + "\n"

    cols = max(1, min(4, len(funcs) + len(classes) + 1))
    lines = ["block-beta", f"  columns {cols}", f'  mod["{source_path.name}"]']
    for fn in funcs[:8]:
        lines.append(f'  {safe_id(fn.name)}["{fn.name}()"]')
    return "\n".join(lines) + "\n"


def main() -> None:
    common_dir: Path | None = None
    args = sys.argv[1:]

    if args and args[0] == "--common-dir":
        if len(args) < 4:
            print(
                "Usage: python generate_mermaid.py [--common-dir <dir>] <output_dir> <py_file> [<py_file> ...]",
                file=sys.stderr,
            )
            sys.exit(1)
        common_dir = Path(args[1])
        args = args[2:]

    if len(args) < 2:
        print(
            "Usage: python generate_mermaid.py [--common-dir <dir>] <output_dir> <py_file> [<py_file> ...]",
            file=sys.stderr,
        )
        sys.exit(1)

    out_root = Path(args[0])
    common_index = index_common_functions(common_dir)

    for file_arg in args[1:]:
        py_path = Path(file_arg)
        if not py_path.exists() or py_path.suffix != ".py":
            continue
        tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))

        rel_parent = py_path.parent
        script_dir = out_root / rel_parent / py_path.stem
        script_dir.mkdir(parents=True, exist_ok=True)

        for dtype in DIAGRAM_TYPES:
            (script_dir / f"{dtype}.mmd").write_text(
                build_diagram(dtype, py_path, tree, common_index), encoding="utf-8"
            )
        print(f"Generated {len(DIAGRAM_TYPES)} diagrams in {script_dir}")


if __name__ == "__main__":
    main()
