from backend.analysis.input_builder import (
    build_analysis_input,
    build_file_analysis,
    build_repository_analysis,
)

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

def test_build_repository_analysis(tmp_path):
    diff_file = {
        "filename": "calculator.py",
        "added_lines": ["return price + quantity"],
        "deleted_lines": ["return price * quantity"],
        "added_line_numbers": [2],
        "deleted_line_numbers": [2],
    }

    source = """def calculator_total(price,quantity):
        return price + quantity
    """

    file_path = tmp_path / "calculator.py"
    file_path.write_text(source, encoding="utf-8")

    result = build_repository_analysis(str(tmp_path), diff_file)

    assert result["filename"] == "calculator.py"
    assert result["relevant_context"][0]["structure_name"] == "calculator_total"
    assert "return price + quantity" in result["relevant_context"][0]["code"]

