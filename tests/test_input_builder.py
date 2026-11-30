from backend.analysis.input_builder import build_analysis_input


def test_build_analysis_input():
    diff_file = {
        "filename": "calculator.py",
        "added_lines": ["return price + quantity"],
        "deleted_lines": ["return price * quantity"],
        "added_line_numbers": [2],
        "deleted_line_numbers": [2],
    }

    code_context = [
        {
            "changed_line": 2,
            "structure_name": "calculator_total",
            "structure_type": "FunctionDef",
            "code": "def calculator_total(price, quantity):\n    return price + quantity",
        }
    ]

    result = build_analysis_input(diff_file, code_context)

    assert result["filename"] == "calculator.py"
    assert result["added_lines"] == ["return price + quantity"]
    assert result["deleted_lines"] == ["return price * quantity"]
    assert result["relevant_context"] == code_context

