from pathlib import Path

DATA_FOLDER = Path("app/data")


def load_document(filename: str):
    """
    Read a text file and return its content.
    """

    file_path = DATA_FOLDER / filename

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return text


if __name__ == "__main__":

    document = load_document("mercedes.txt")

    print(document)