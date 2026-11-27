from pathlib import Path
def read_file(repo_path:str, filename: str) -> str:
    
    file_path = Path(repo_path)/ filename
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {filename}")

    return file_path.read_text(encoding="utf-8")