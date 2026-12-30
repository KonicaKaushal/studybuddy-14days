
from studybuddy.kb import get_retriever


question = "How are large language models trained?"


# Normal semantic search with k=2
print("\nNORMAL SEARCH: k=2")

retriever_2 = get_retriever(k=2)

for doc in retriever_2.invoke(question):
    print("\nSource:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Text:", doc.page_content[:200])


# Normal semantic search with k=6
print("\nNORMAL SEARCH: k=6")

retriever_6 = get_retriever(k=6)

for doc in retriever_6.invoke(question):
    print("\nSource:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Text:", doc.page_content[:200])


# MMR search with k=6
print("\nMMR SEARCH: k=6")

mmr_retriever = get_retriever(
    k=6,
    search_type="mmr"
)

for doc in mmr_retriever.invoke(question):
    print("\nSource:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Text:", doc.page_content[:200])
