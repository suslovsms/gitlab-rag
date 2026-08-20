
def chunk_by_lines(text: str, max_lines: int = 50) -> list[str]:
    start = 0
    end = max_lines
    result = []
    split_text = text.splitlines()

    while start < len(split_text):
        chunk_lines = split_text[start:end]
        if not chunk_lines:
            break
        result.append("\n".join(chunk_lines))
        start += max_lines
        end += max_lines
    return result


