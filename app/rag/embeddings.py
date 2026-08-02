from sentence_transformers import SentenceTransformer


class EmbeddingModel:
    """
    Creates vector embeddings from text using Sentence Transformers.
    """

    def __init__(self):
        # Load model once
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def create_embedding(self, text: str):
        """
        Convert a single text into a vector.
        """

        embedding = self.model.encode(text)

        return embedding

    def create_embeddings(self, chunks: list):
        """
        Convert multiple chunks into vectors.
        """

        embeddings = self.model.encode(chunks)

        return embeddings


if __name__ == "__main__":

    embedding_model = EmbeddingModel()

    sample_text = """
    Mercedes-Benz S-Class S580 uses a 4.0-liter V8 Biturbo engine.
    """

    vector = embedding_model.create_embedding(sample_text)

    print("Embedding Created Successfully")
    print(f"Vector Length : {len(vector)}")
    print(f"First 10 Values :\n{vector[:10]}")