from .chunk_builder import build_chunks_for_file
from .embeddings.local_embedder import embed_chunks
from ..common.embeddings.index_records import make_index_records
from ..common.embeddings.types import IndexedRecord



def index_one_file( repo_path, commit_sha, file_path) -> list[IndexedRecord]:
    chunks = build_chunks_for_file(repo_path, commit_sha, file_path)
    vectors = embed_chunks(chunks)
    return make_index_records(chunks, vectors)