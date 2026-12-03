
from dataclasses import dataclass


@dataclass(frozen=True)
class TextChunk:
    index: int
    content: str


def split_into_chunks(
    text: str,
    max_chars: int = 3000,
    overlap_chars: int = 300,
) -> list[TextChunk]:
    if max_chars <= 0:
        raise ValueError("max_chars must be positive.")

    if overlap_chars < 0 or overlap_chars >= max_chars:
        raise ValueError("Invalid overlap_chars.")

    text = text.strip()
    if not text:
        return []

    chunks: list[str] = []
    start = 0

    while start < len(text):
        end = min(start + max_chars, len(text))

        if end < len(text):
            # Prefer paragraph boundaries, then word boundaries.
            boundary = text.rfind(
                "\n\n", start + max_chars // 2, end
            )

            if boundary == -1:
                boundary = text.rfind(
                    " ", start + max_chars // 2, end
                )

            if boundary > start:
                end = boundary

        content = text[start:end].strip()

        if content:
            chunks.append(content)

        if end >= len(text):
            break

        start = max(start + 1, end - overlap_chars)

    return [
        TextChunk(index=i, content=content)
        for i, content in enumerate(chunks)
    ]
