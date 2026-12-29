
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings

from studybuddy.loaders import load_all


# Split documents into smaller chunks for retrieval
def split_docs(docs, chunk_size=1000, chunk_overlap=200):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
        add_start_index=True
    )

    chunks = splitter.split_documents(docs)

    return chunks


# Load a local Hugging Face embedding model
def get_embeddings():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings


# Run this file directly to test document splitting
if __name__ == "__main__":
    docs = load_all("data")

    print("Original documents:", len(docs))

    for size in [300, 1000, 2000]:
        chunks = split_docs(
            docs,
            chunk_size=size,
            chunk_overlap=200
        )

        print(f"\nChunk size: {size}")
        print("Number of chunks:", len(chunks))

        if chunks:
            print("First chunk preview:")
            print(chunks[0].page_content[:300])

            print("Metadata:", chunks[0].metadata)
