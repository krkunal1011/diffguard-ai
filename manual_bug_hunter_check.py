from backend.agents.bug_hunter import analyze_code

analysis_input = {
    "filename": "calculator.py",
    "added_lines": ["    return price + quantity"],
    "deleted_lines": ["    return price * quantity"],
    "added_line_numbers": [2],
    "deleted_line_numbers": [2],
    "relevant_context": [
        {
            "changed_line": 2,
            "structure_name": "calculator_total",
            "structure_type": "FunctionDef",
            "code": (
                "def calculator_total(price, quantity):\n"
                "    return price + quantity"
            )
        }
    ]
}

findings = analyze_code(analysis_input)

for finding in findings:
    print(finding.model_dump_json(indent=2))

if not findings:
    print("No bugs detected.")