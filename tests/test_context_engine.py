from pathlib import Path

from backend.context.diff_parser import parse_diff
from backend.context.repository_reader import read_file
from backend.context.code_analyzer import extract_changed_context


def test_context_engine(tmp_path):
    diff_text = Path("tests/sample.diff").read_text()
    parsed_diff = parse_diff(diff_text)

    repo_path = tmp_path
    filename = parsed_diff[0]["filename"]

    source_code = """def calculator_total(price, quantity):
    return price + quantity
"""

    file_path = repo_path / filename
    file_path.write_text(source_code, encoding="utf-8")

    source = read_file(str(repo_path), filename)

    result = extract_changed_context(
        source,
        parsed_diff[0]["added_line_numbers"]
    )

    assert len(result) == 1
    assert result[0]["structure_name"] == "calculator_total"
    assert result[0]["changed_line"] == 2
    assert "return price + quantity" in result[0]["code"]