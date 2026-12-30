from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from studybuddy.loaders import load_all


# Split documents into chunks
def split_docs(docs, chunk_size=1000, chunk_overlap=200):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
        add_start_index=True
    )

    return splitter.split_documents(docs)


# Load local embedding model
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


# Create or load persistent Chroma index
def build_index():
    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory="./chroma_db"
    )

    # Check if the collection already has documents
    existing = store.get(limit=1)

    if not existing["ids"]:
        print("Building StudyBuddy knowledge base...")

        docs = load_all("data")
        chunks = split_docs(docs)

        if not chunks:
            raise ValueError(
                "No document chunks found. Check your data folder."
            )

        store.add_documents(chunks)

        print(f"Indexed {len(chunks)} chunks.")

    else:
        print("Existing Chroma index found. Reusing it.")

    return store


# Get semantic search retriever
def get_retriever(k=4, search_type="similarity"):
    store = build_index()

    if search_type == "mmr":
        return store.as_retriever(
            search_type="mmr",
            search_kwargs={
                "k": k,
                "fetch_k": max(10, k * 2)
            }
        )

    return store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k}
    )


# Run this module directly
if __name__ == "__main__":
    store = build_index()

    print("\nKnowledge base ready!")

    print("Stored chunks:", store._collection.count())

    retriever = get_retriever(k=3)

    results = retriever.invoke("How are LLMs trained?")

    for doc in results:
        print("\nSource:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print("Text:", doc.page_content[:200])
