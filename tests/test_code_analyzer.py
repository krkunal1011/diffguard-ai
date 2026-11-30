from backend.context.code_analyzer import analyze_code
from backend.context.code_analyzer import extract_structure_code
from backend.context.code_analyzer import extract_changed_context
from backend.context.code_analyzer import analyze_code, find_structure
from backend.analysis.input_builder import build_analysis_input, build_file_analysis

def test_analyze_code():
    source = """
def calculate(price, quantity):
    return price * quantity

class Order:
    def process(self):
        print("Processing")

async def fetch_data():
    pass
"""

    result = analyze_code(source)

    assert any(item["name"] == "calculate" and item["type"] == "FunctionDef" for item in result)
    assert any(item["name"] == "Order" and item["type"] == "ClassDef" for item in result)
    assert any(item["name"] == "process" and item["type"] == "FunctionDef" for item in result)
    assert any(item["name"] == "fetch_data" and item["type"] == "AsyncFunctionDef" for item in result)

def test_find_structure():
    structures = [
        {
            "type": "FunctionDef",
            "name": "calculate_total",
            "start_line": 5,
            "end_line": 10
        },
        {
            "type": "FunctionDef",
            "name": "validate_order",
            "start_line": 12,
            "end_line": 18
        }
    ]

    result = find_structure(structures, 8)

    assert result["name"] == "calculate_total"

def test_extract_structure_code():
    source = """def calculate_total(price, quantity):
    return price * quantity

def validate_order():
    return True
"""

    structure = {
        "type": "FunctionDef",
        "name": "calculate_total",
        "start_line": 1,
        "end_line": 2
    }

    result = extract_structure_code(source, structure)

    assert "def calculate_total" in result
    assert "return price * quantity" in result
    assert "def validate_order" not in result

def test_extract_changed_context():
    source = """def calculate_total(price, quantity):
    return price * quantity

def validate_order():
    return True
"""

    result = extract_changed_context(source, [2])

    assert len(result) == 1
    assert result[0]["changed_line"] == 2
    assert result[0]["structure_name"] == "calculate_total"
    assert "return price * quantity" in result[0]["code"]

def test_build_file_analysis():
    diff_file = {
        "filename": "calculator.py",
        "added_lines": ["return price + quantity"],
        "deleted_lines": ["return price * quantity"],
        "added_line_numbers": [2],
        "deleted_line_numbers": [2],
    }

    source = """def calculator_total(price, quantity):
    return price + quantity
"""

    result = build_file_analysis(diff_file, source)

    assert result["filename"] == "calculator.py"
    assert result["relevant_context"][0]["structure_name"] == "calculator_total"
    assert "return price + quantity" in result["relevant_context"][0]["code"] 