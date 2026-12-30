
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


# Retrieve relevant passages from StudyBuddy's knowledge base
retriever = get_retriever(k=4)


# Prompt tells the LLM to stay grounded in the retrieved notes
rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are StudyBuddy, a helpful AI study assistant.

Answer the student's question using ONLY the provided context.

Rules:
1. Do not use outside knowledge to fill gaps.
2. If the context does not contain the answer, say:
   "I don't know from these notes."
3. Explain concepts clearly and simply.
4. Do not invent facts, filenames, or page numbers.
5. Cite sources using the source labels provided in the context.
6. If multiple sources support the answer, cite the relevant ones.

Context:
{context}
"""
    ),
    (
        "human",
        "{question}"
    ),
])


# Format retrieved documents with source metadata
def format_docs(docs):
    formatted = []

    for doc in docs:
        source = doc.metadata.get("source", "Unknown source")
        page = doc.metadata.get("page")

        # PDF loaders usually use zero-based page indexing
        if page is not None:
            page = page + 1
        else:
            page = "N/A"

        formatted.append(
            f"[Source: {source} | Page: {page}]\n"
            f"{doc.page_content}"
        )

    return "\n\n".join(formatted)


# RAG chain
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)


# Test from terminal
if __name__ == "__main__":
    question = input("Ask StudyBuddy about your notes: ")

    answer = rag_chain.invoke(question)

    print("\nStudyBuddy Answer:\n")
    print(answer)
