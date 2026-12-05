from backend.context.code_analyzer import extract_changed_context
from backend.context.repository_reader import read_file
def build_analysis_input(diff_file: dict, code_context: list[dict]) -> dict:
    return {
        "filename": diff_file["filename"],
        "added_lines": diff_file["added_lines"],
        "deleted_lines": diff_file["deleted_lines"],
        "added_line_numbers": diff_file["added_line_numbers"],
        "deleted_line_numbers": diff_file["deleted_line_numbers"],
        "relevant_context": code_context,
    }


def build_file_analysis(diff_file: dict, source: str) -> dict:
    code_context = extract_changed_context(
        source,
        diff_file["added_line_numbers"]
    )

    return build_analysis_input(diff_file, code_context)


def build_repository_analysis(repo_path: str, diff_file: dict) ->dict:
    source =read_file(repo_path, diff_file ["filename"])

    return build_file_analysis(diff_file, source)