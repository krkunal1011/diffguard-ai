from unidiff import PatchSet

def parse_diff(diff_text: str) -> list[dict]:
    patch =PatchSet(diff_text.splitlines(keepends=True))

    files =[]

    for file in patch:
        filename = file.path
        added_lines = []
        deleted_lines =[]

        for hunk in file:
            for line in hunk:
                if line.is_added:
                    added_lines.append(line.value)
                elif line.is_removed:
                    deleted_lines.append(line.value)


        files.append({
            "filename": filename,
            "added_lines": added_lines,
            "deleted_lines": deleted_lines,
        })
    return files   


