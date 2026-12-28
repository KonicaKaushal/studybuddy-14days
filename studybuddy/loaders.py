
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
)


def load_all(folder="data"):
    """
    Load all PDF and TXT files from a folder.

    Returns:
        A list of LangChain Document objects.
    """

    folder_path = Path(folder)

    if not folder_path.exists():
        raise FileNotFoundError(
            f"Folder not found: {folder_path}"
        )

    documents = []

    for file_path in folder_path.iterdir():

        if not file_path.is_file():
            continue

        suffix = file_path.suffix.lower()

        if suffix == ".pdf":
            loader = PyPDFLoader(str(file_path))
            loaded_docs = loader.load()

        elif suffix == ".txt":
            loader = TextLoader(
                str(file_path),
                encoding="utf-8"
            )
            loaded_docs = loader.load()

        else:
            continue

        documents.extend(loaded_docs)

    return documents


if __name__ == "__main__":
    docs = load_all("data")

    print("Total documents loaded:", len(docs))

    for doc in docs:
        print("\nSource:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page", "N/A"))
        print("Text length:", len(doc.page_content))
        print("Preview:", doc.page_content[:200])
