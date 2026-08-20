from .git_files import read_file_at_commit
from ..common.chunking.file_chunks import build_chunks_from_text

def build_chunks_for_file(repo_path, commit_sha, file_path, max_lines=50):
    text = read_file_at_commit(repo_path, commit_sha, file_path)

    return build_chunks_from_text(
        text=text,
        file_path=file_path,
        commit_sha=commit_sha,
        max_lines=max_lines,
    )