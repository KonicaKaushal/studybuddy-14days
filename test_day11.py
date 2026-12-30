
from studybuddy.rag import rag_chain


answerable_questions = [
    "What is generative AI?",
    "How does machine learning work?",
    "What is prompt engineering?",
    "What are the applications of AI?",
    "What are the challenges of generative AI?"
]

unanswerable_questions = [
    "What is the capital of Brazil?",
    "Who won the FIFA World Cup in 1998?"
]


print("\n========== ANSWERABLE QUESTIONS ==========\n")

for question in answerable_questions:

    print("\nQuestion:", question)

    answer = rag_chain.invoke(question)

    print("Answer:", answer)

    print("-" * 60)


print("\n========== UNANSWERABLE QUESTIONS ==========\n")

for question in unanswerable_questions:

    print("\nQuestion:", question)

    answer = rag_chain.invoke(question)

    print("Answer:", answer)

    if "I don't know from these notes" in answer:
        print("PASS: Model acknowledged missing information.")
    else:
        print("CHECK: Model may have answered without support.")

    print("-" * 60)
