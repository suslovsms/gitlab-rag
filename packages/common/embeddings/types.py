from dataclasses import dataclass

@dataclass
class EmbeddingVector:
    values: list[float]
    model_name: str
    dimensions: int

@dataclass
class IndexedRecord:
    id: str
    text: str
    file_path: str
    commit_sha: str
    chunk_index: int
    embedding: list[float]
    model_name: str
