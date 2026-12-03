
import os
from typing import Literal

from dotenv import load_dotenv
from google import genai
from google.genai import types


EmbeddingTask = Literal["RETRIEVAL_DOCUMENT", "RETRIEVAL_QUERY"]


class EmbeddingService:
    """Generate text embeddings using Google's Gemini API."""

    def __init__(self) -> None:
        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("GEMINI_API_KEY is not configured.")

        self.model = os.getenv(
            "GEMINI_EMBEDDING_MODEL",
            "gemini-embedding-001",
        )
        self.dimensions = int(
            os.getenv("GEMINI_EMBEDDING_DIMENSIONS", "384")
        )

        self.client = genai.Client(api_key=api_key)

    def embed_many(
        self,
        texts: list[str],
        task_type: EmbeddingTask,
    ) -> list[list[float]]:
        """Generate embeddings for multiple texts in one API request."""

        if not texts:
            return []

        if any(not text.strip() for text in texts):
            raise ValueError("Input texts must not be empty.")

        response = self.client.models.embed_content(
            model=self.model,
            contents=texts,
            config=types.EmbedContentConfig(
                task_type=task_type,
                output_dimensionality=self.dimensions,
            ),
        )

        embeddings = response.embeddings

        if embeddings is None or len(embeddings) != len(texts):
            raise RuntimeError(
                "Gemini returned an unexpected number of embeddings."
            )

        results: list[list[float]] = []

        for embedding in embeddings:
            values = embedding.values

            if values is None or len(values) != self.dimensions:
                raise RuntimeError(
                    f"Expected {self.dimensions} dimensions."
                )

            results.append(list(values))

        return results

    def embed(
        self,
        text: str,
        task_type: EmbeddingTask,
    ) -> list[float]:
        """Generate an embedding for a single text."""

        return self.embed_many([text], task_type)[0]
