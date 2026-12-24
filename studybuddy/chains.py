from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

llm = get_llm()

# Chain 1: Explain a topic
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a patient teacher. Explain topics to a "
        "{level} learner in under 120 words using simple language."
    ),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | StrOutputParser()


# Chain 2: Convert the explanation into revision notes
revision_prompt = ChatPromptTemplate.from_template(
    "Convert the following explanation into exactly "
    "3 short revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)


if __name__ == "__main__":

    # Test explanation chain
    explanation = explain_chain.invoke({
        "level": "college",
        "topic": "Embeddings"
    })

    print("\nEXPLANATION:")
    print(explanation)

    # Test two-step study chain
    notes = study_chain.invoke({
        "level": "college",
        "topic": "Embeddings"
    })

    print("\nREVISION NOTES:")
    print(notes)

    # Batch processing
    topics = [
        {"level": "college", "topic": "Tokens"},
        {"level": "college", "topic": "Temperature"},
        {"level": "college", "topic": "Context Window"}
    ]

    results = study_chain.batch(topics)

    print("\nBATCH RESULTS:")

    for topic, result in zip(topics, results):
        print(f"\n{topic['topic']}:")
        print(result)
