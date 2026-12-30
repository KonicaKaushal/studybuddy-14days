
from studybuddy.kb import get_retriever


questions = [
    "How are large language models trained?",
    "What is artificial intelligence?",
    "How does machine learning learn from data?",
    "What are the advantages of neural networks?",
    "What are the challenges of using AI?"
]


for question in questions:
    print("\n" + "=" * 70)
    print("QUESTION:", question)

    retriever = get_retriever(k=3)
    results = retriever.invoke(question)

    for i, doc in enumerate(results, start=1):
        print(f"\nResult {i}")
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print("Content:", doc.page_content[:250])
