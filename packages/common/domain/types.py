from dataclasses import dataclass
from enum import Enum

class Statuses(Enum):
    COMPLETED = "completed"
    FAILED = "failed"
    RUNNING = "running"

@dataclass
class Repository:
    id: int
    path: str
    last_indexed_commit_sha: str | None = None

@dataclass
class IndexJobInput:
    repository_id: int
    commit_sha: str

@dataclass
class IndexJobResult:
    commit_sha: str
    files_processed: int
    status: Statuses

@dataclass
class CodeChunk:
    text: str
    file_path: str
    commit_sha: str
    chunk_index: int
