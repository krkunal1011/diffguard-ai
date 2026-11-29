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
