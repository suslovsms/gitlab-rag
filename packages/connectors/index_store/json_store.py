from packages.common.embeddings.types import IndexedRecord
import dataclasses
import json
from pathlib import Path

def save_index(records: list[IndexedRecord], file_path: str) -> None:
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)

    result = [dataclasses.asdict(record) for record in records]
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4, ensure_ascii=False)

def load_index(file_path: str) -> list[IndexedRecord]:
    with open(file_path, "r", encoding="utf-8") as file:
        loaded_data = json.load(file)
        return [IndexedRecord(**item) for item in loaded_data]
