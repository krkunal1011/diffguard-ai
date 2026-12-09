from typing import Literal
from pydantic import BaseModel
from backend.agents.bug_hunter import get_groq_client

class TestGap(BaseModel):
    title: str
    description: str
    severity: Literal["low", "medium", "high"]
    file_path: str
    line_number: int
    recommendation: str

class TestAnalystResult(BaseModel):
    findings: list[TestGap]

TestGap.__test__ =False
TestAnalystResult.__test__ =False

def build_test_analyst_prompt(analysis_input: dict) -> str:
    return f"""
You are an experienced software test engineer.

Your task is to identify missing or insufficient tests
for the provided code changes.

Filename:
{analysis_input["filename"]}

Added lines:
{analysis_input["added_lines"]}

Deleted lines:
{analysis_input["deleted_lines"]}

Relevant code context:
{analysis_input["relevant_context"]}

Instructions:
1. Identify important behavior that is not adequately tested.
2. Consider edge cases and regression scenarios.
3. Focus only on test coverage gaps introduced by the changes.
4. Do not report generic testing advice.
5. Do not invent existing tests or test files.
6. Assign severity: low, medium, or high.
7. Provide a recommendation for the missing test.
8. If no meaningful gaps are identified, return an empty findings list.
"""

def analyze_test_gaps(analysis_input: dict) -> list[TestGap]:
    client = get_groq_client()
    prompt = build_test_analyst_prompt(analysis_input)

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role":"user", "content": prompt}
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "test_analyst_result",
                "strict": False,
                "schema": TestAnalystResult.model_json_schema()
            }
        }
    )

    response_content = response.choices[0].message.content
    result = TestAnalystResult.model_validate_json(response_content)

    return result.findings