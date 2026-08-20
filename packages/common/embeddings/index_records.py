from .types import EmbeddingVector, IndexedRecord
from packages.common.domain.types import CodeChunk

def make_index_records(chunks: list[CodeChunk], vectors: list[EmbeddingVector]) -> list[IndexedRecord]:
    if not len(chunks) == len(vectors):
        raise ValueError("The quantity of chunks and vectors must be equal")
    result = []
    for i in range(len(chunks)):
        chunk = chunks[i]
        vector = vectors[i]

        result.append(IndexedRecord(
                id=f"{chunk.commit_sha}:{chunk.file_path}:{chunk.chunk_index}",
                text=chunk.text,
                file_path=chunk.file_path,
                commit_sha=chunk.commit_sha,
                chunk_index=chunk.chunk_index,
                embedding=vector.values,
                model_name=vector.model_name
        ))
    return result