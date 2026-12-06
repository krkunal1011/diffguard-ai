from pydantic import BaseModel
from typing import Literal

class BugFinding(BaseModel):
    title: str
    description: str 
    severity: Literal["low", "medium", "high", "critical"]
    file_path: str
    line_number: int
    reasoning: str

