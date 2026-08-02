from chromadb import PersistentClient

from ingest import load_document
from chunker import split_text
from embeddings import EmbeddingModel


class VectorStore:

    def __init__(self):

        # Create/Open Chroma database
        self.client = PersistentClient(path="app/chroma_db")

        # Create collection
        self.collection = self.client.get_or_create_collection(
            name="cars"
        )

        # Load embedding model
        self.embedding_model = EmbeddingModel()

    def index_document(self, filename):

        # Read document
        document = load_document(filename)

        # Split document
        chunks = split_text(document)

        print(f"Total Chunks : {len(chunks)}")

        for index, chunk in enumerate(chunks):

            embedding = self.embedding_model.create_embedding(chunk)

            self.collection.add(
                ids=[f"{filename}_{index}"],
                documents=[chunk],
                embeddings=[embedding.tolist()],
                metadatas=[
                    {
                        "source": filename,
                        "chunk": index
                    }
                ]
            )

        print("Document Indexed Successfully")


if __name__ == "__main__":

    vector_store = VectorStore()

    vector_store.index_document("mercedes.txt")