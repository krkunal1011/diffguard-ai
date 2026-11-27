import pytest
from backend.context.repository_reader import read_file

def test_read_file():
    source = read_file(".", "backend/context/diff_parser.py")

    assert "def parse_diff" in source

def test_missing_file():
    with pytest.raises(FileNotFoundError):
        read_file(".", "missing.py")