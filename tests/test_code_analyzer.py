from backend.context.code_analyzer import analyze_code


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