import ast

def analyze_code(source: str) -> list[dict]:
    tree = ast.parse(source)
    structures = []

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            structures.append({
                 "type": type(node).__name__,
                 "name": node.name,
                 "start_line": node.lineno,
                 "end_line": node.end_lineno,
            })
    return structures

def find_structure(structures: list[dict], changed_line: int) -> dict | None:
    matches = []

    for structure in structures:
        if structure["start_line"] <= changed_line <= structure["end_line"]:
            matches.append(structure)

    if not matches:
        return None

    return min(matches, key=lambda item: item["end_line"] - item["start_line"])

def extract_structure_code(source: str, structure: dict) -> str:
    lines = source.splitlines()

    start = structure["start_line"] - 1
    end = structure["end_line"]

    return "\n".join(lines[start:end])

def extract_changed_context(source: str, changed_lines: list[int]) -> list[dict]:
    structures = analyze_code(source)
    results = []

    for line in changed_lines:
        structure = find_structure(structures, line)

        if structure:
            code = extract_structure_code(source, structure)

            results.append({
                "changed_line": line,
                "structure_name": structure["name"],
                "structure_type": structure["type"],
                "code": code,
            })

    return results