
from app.services.chunking import split_into_chunks


def main() -> None:
    text = (
        "# Kubernetes API Migration\n\n"
        "The first paragraph explains API deprecation.\n\n"
        "The second paragraph explains migration to a supported API.\n\n"
        "The third paragraph explains compatibility."
    )

    chunks = split_into_chunks(text, max_chars=100, overlap_chars=20)

    for chunk in chunks:
        print(f"Chunk {chunk.index}: {len(chunk.content)} characters")
        print(chunk.content)
        print("---")

    assert chunks
    assert all(len(chunk.content) <= 100 for chunk in chunks)


if __name__ == "__main__":
    main()
