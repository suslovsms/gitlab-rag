from .git_diff import get_changed_files_path
from .chunk_builder import build_chunks_for_file
from .helpers import should_index_file


def get_chunks_from_commit(repo_path, old_sha, new_sha):
    result = []
    for file in get_changed_files_path(repo_path, old_sha, new_sha):
        if not should_index_file(file):
            continue
        result.extend(build_chunks_for_file(repo_path, new_sha, file))
    return result
