from pathlib import Path
from backend.context.diff_parser import parse_diff

diff_text = Path("tests/sample.diff").read_text()

result = parse_diff(diff_text)

print(result)