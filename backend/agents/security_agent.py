import sys
import json
import subprocess
import tempfile
from pathlib import Path
from typing import Literal

from pydantic import BaseModel

class SecurityFinding(BaseModel):
    title: str
    description: str
    severity: Literal["low", "medium", "high"]
    confidence: Literal["low", "medium", "high"]
    file_path: str
    line_number: int
    test_id: str


def scan_with_bandit(source_code: str, filename: str) -> list[SecurityFinding]:
    with tempfile.TemporaryDirectory() as temp_dir:
        file_path = Path(temp_dir) / Path(filename).name
        file_path.write_text(source_code, encoding="utf-8")

        result = subprocess.run( 
            [sys.executable, "-m", "bandit", "-f", "json", str(file_path)],
            capture_output=True,
            text=True
        )
        report = json.loads(result.stdout)

    findings = []
    for issue in report["results"]:
        findings.append(
             SecurityFinding(
                title=issue["test_name"],
                description=issue["issue_text"],
                severity=issue["issue_severity"].lower(),
                confidence=issue["issue_confidence"].lower(),
                file_path=filename,
                line_number=issue["line_number"],
                test_id=issue["test_id"]
            )
        )

    return findings