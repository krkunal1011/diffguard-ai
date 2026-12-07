from pydantic import BaseModel
from typing import Literal

class BugFinding(BaseModel):
    title: str
    description: str 
    severity: Literal["low", "medium", "high", "critical"]
    file_path: str
    line_number: int
    reasoning: str

def analyze_code(analysis_input: dict) -> list[BugFinding]:

    filename = analysis_input["filename"]
    added_lines = analysis_input["added_lines"]
    deleted_lines = analysis_input["deleted_lines"]
    relevant_context =analysis_input["relevant_context"]

