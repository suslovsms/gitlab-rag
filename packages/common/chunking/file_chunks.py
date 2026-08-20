from ..domain.types import CodeChunk
from .text_chunker import chunk_by_lines

def build_chunks_from_text(
    text: str,
    file_path: str,
    commit_sha: str,
    max_lines: int = 50,
) -> list[CodeChunk]:
    chunks = chunk_by_lines(text, max_lines)
    result = []
    for index, chunk in enumerate(chunks):
        result.append(CodeChunk(
            text=chunk,
            file_path=file_path,
            commit_sha=commit_sha,
            chunk_index=index,
        ))
    return result