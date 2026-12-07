import os
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
from typing import Literal

class BugFinding(BaseModel):
    title: str
    description: str 
    severity: Literal["low", "medium", "high", "critical"]
    file_path: str
    line_number: int
    reasoning: str

class BugHunterResult(BaseModel):
    findings: list[BugFinding]



def get_groq_client():
    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found")
    return Groq(api_key=api_key)

def build_bug_hunter_prompt(analysis_input: dict) -> str:
    return f"""
You are an expert Python code reviewer.

Your task is to identify logical bugs in the provided code changes.

Review the following information:

Filename:
{analysis_input["filename"]}

Added lines:
{analysis_input["added_lines"]}

Deleted lines:
{analysis_input["deleted_lines"]}

Relevant code context:
{analysis_input["relevant_context"]}

Instructions:
1. Focus on logical bugs introduced by the changes.
2. Check whether the new code changes the intended behavior incorrectly.
3. Use the surrounding code context to understand the function.
4. Do not report style issues or speculative problems.
5. Do not invent bugs.
6. Assign severity: low, medium, high, or critical.
7. Provide the exact affected line number.
8. If no genuine bugs are found, return an empty findings list.
"""

def analyze_code(analysis_input: dict) -> list[BugFinding]:
    client = get_groq_client()

    prompt = build_bug_hunter_prompt(analysis_input)

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "bug_hunter_result",
                "strict": False,
                "schema": BugHunterResult.model_json_schema()
            }
        }
    )

    response_content = response.choices[0].message.content

    result = BugHunterResult.model_validate_json(response_content)

    return result.findings

