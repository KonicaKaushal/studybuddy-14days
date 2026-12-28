from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_text_splitters import RecursiveCharacterTextSplitter

llm = get_llm()


# Day 4: Explain a topic
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "Explain topics to a {level} learner in under 120 words."
    ),
    ("human", "Explain {topic}."),
])

explain_chain = explain_prompt | llm | StrOutputParser()


# Day 4: Explain first, then make revision points
revision_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into 3 short revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)


# Day 5: Generate five flashcards
def make_flashcards(topic: str):
    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Make exactly five beginner-friendly flashcards about {topic}. "
        "Keep the answers concise and factually correct."
    )

    return result


# Day 5: Generate three quiz questions
def make_quiz(topic: str):
    quiz_maker = llm.with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"Create exactly three beginner-friendly multiple-choice "
        f"questions about {topic}. Each question must have exactly "
        "four options and one correct answer. The correct_index must "
        "be zero-based (0, 1, 2, or 3). Include a brief explanation."
    )

    # Additional validation after model response
    for question in result.questions:
        if len(question.options) != 4:
            raise ValueError("Each question must have four options.")

        if not 0 <= question.correct_index <= 3:
            raise ValueError("Correct answer index must be from 0 to 3.")

    return result


# Day 8: Summarisation

summary_prompt = ChatPromptTemplate.from_template(
    """
Summarise the following study material for a college student.

Rules:
- Use simple, clear language.
- Highlight the most important concepts.
- Present the summary in 5 bullet points.
- Do not add facts that are not present in the source.

Document:
{text}
"""
)

summarise_chain = summary_prompt | llm | StrOutputParser()


def summarise_stuff(documents):
    """
    Summarise all documents together.
    Suitable for short material that fits the model context.
    """

    text = "\n\n".join(
        doc.page_content for doc in documents
    )

    return summarise_chain.invoke({"text": text})


def summarise_map_reduce(documents):
    """
    Summarise each chunk separately, then summarise
    the intermediate summaries.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=3000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    # Map: create a summary for every chunk
    chunk_summaries = summarise_chain.batch(
        [
            {"text": chunk.page_content}
            for chunk in chunks
        ]
    )

    # Reduce: combine the chunk summaries
    combined_summaries = "\n\n".join(chunk_summaries)

    final_summary = summarise_chain.invoke(
        {"text": combined_summaries}
    )

    return final_summary


if __name__ == "__main__":
    topic = "Prompt Templates"

    print("\n===== FLASHCARDS =====")
    flashcards = make_flashcards(topic)

    for i, card in enumerate(flashcards.cards, start=1):
        print(f"\nCard {i}")
        print("Q:", card.question)
        print("A:", card.answer)

    print("\n===== QUIZ =====")
    quiz = make_quiz(topic)

    score = 0

    for i, question in enumerate(quiz.questions, start=1):
        print(f"\nQuestion {i}: {question.question}")

        for index, option in enumerate(question.options):
            print(f"{index + 1}. {option}")

        while True:
            try:
                answer = int(input("Your answer (1-4): "))
                if 1 <= answer <= 4:
                    break
                print("Enter a number from 1 to 4.")
            except ValueError:
                print("Please enter a number.")

        # Convert user's 1–4 answer into Python's 0–3 index
        user_index = answer - 1

        if user_index == question.correct_index:
            print("Correct!")
            score += 1
        else:
            correct_option = question.options[question.correct_index]
            print("Incorrect.")
            print("Correct answer:", correct_option)

        print("Explanation:", question.explanation)

    print(f"\nFinal Score: {score}/{len(quiz.questions)}")
