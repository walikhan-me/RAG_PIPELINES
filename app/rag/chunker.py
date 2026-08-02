from ingest import load_document


def split_text(text):
    """
    Split document into logical chunks based on blank lines.
    """

    chunks = []

    for chunk in text.split("\n\n"):
        chunk = chunk.strip()

        if chunk:
            chunks.append(chunk)

    return chunks


if __name__ == "__main__":

    document = load_document("mercedes.txt")

    chunks = split_text(document)

    print(f"Total Chunks: {len(chunks)}\n")

    for i, chunk in enumerate(chunks, start=1):
        print("=" * 60)
        print(f"Chunk {i}")
        print("=" * 60)
        print(chunk)
        print()