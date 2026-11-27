from unidiff import PatchSet

def parse_diff(diff_text: str) -> list[dict]:
    patch =PatchSet(diff_text.splitlines(keepends=True))

    files =[]

    for file in patch:
        filename = file.path
        added_lines = []
        deleted_lines =[]
        added_lines_numbers = []
        deleted_lines_numbers =[]


        for hunk in file:
            for line in hunk:
                if line.is_added:
                    added_lines.append(line.value)
                    added_lines_numbers.append(line.target_line_no)

                elif line.is_removed:
                    deleted_lines.append(line.value)
                    deleted_lines_numbers.append(line.source_line_no)


        files.append({
            "filename": filename,
            "added_lines": added_lines,
            "deleted_lines": deleted_lines,
            "added_line_numbers": added_lines_numbers,
            "deleted_line_numbers": deleted_lines_numbers,
        })
    return files   


