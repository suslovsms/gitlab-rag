from sentence_transformers import SentenceTransformer
from packages.common.embeddings.types import EmbeddingVector
from packages.common.domain.types import CodeChunk

_model = None

def _get_model(model_name: str) -> SentenceTransformer:
    global _model
    if _model is None:
        _model = SentenceTransformer(model_name)
    return _model

def embed_text(text: str, model_name: str = "sentence-transformers/all-MiniLM-L6-v2") -> EmbeddingVector:
    model = _get_model(model_name)
    vector = model.encode(text)
    values = vector.tolist()

    return EmbeddingVector(
        values=values,
        model_name=model_name,
        dimensions=len(values)
    )

def embed_chunks(chunks: list[CodeChunk], model_name: str = "sentence-transformers/all-MiniLM-L6-v2") -> list[EmbeddingVector]:
    return [embed_text(chunk.text) for chunk in chunks]

if __name__ == "__main__":

    from packages.connectors.chunk_builder import build_chunks_for_file

    repo = "/Users/suslovms/Desktop/Development/rag-system/sample-codebase"
    sha = "8f13f83"

    chunks = build_chunks_for_file(repo, sha, "app/auth.py")
    vectors = embed_chunks(chunks)
    assert len(vectors) == len(chunks)
    print(f"chunks: {len(chunks)}, vectors: {len(vectors)}, dim: {vectors[0].dimensions}")


