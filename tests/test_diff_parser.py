from pathlib import Path
from backend.context.diff_parser import parse_diff

def test_parse_diff():
    diff_text = Path("tests/sample.diff").read_text()
    result = parse_diff(diff_text)

    assert result[0]["filename"] == "calculator.py"
    assert "return price + quantity" in result[0]["added_lines"][0]
    assert "return price * quantity" in result[0]["deleted_lines"][0]
    assert result[0]["added_line_numbers"] == [2]
    assert result[0]["deleted_line_numbers"] == [2]