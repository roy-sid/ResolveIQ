
from app.services.embedding import EmbeddingService


def main() -> None:
    service = EmbeddingService()

    texts = [
        "Kubernetes removed a deprecated API endpoint.",
        "The application fails because it uses an unsupported API version.",
    ]

    vectors = service.embed_many(
        texts,
        task_type="RETRIEVAL_DOCUMENT",
    )

    print(f"Input texts: {len(texts)}")
    print(f"Returned embeddings: {len(vectors)}")
    print(f"Dimensions per embedding: {[len(v) for v in vectors]}")


if __name__ == "__main__":
    main()
