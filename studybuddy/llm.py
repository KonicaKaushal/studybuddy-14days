from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(temperature=0.3):
    """Create and return a Groq chat model."""
    return ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=temperature
    )


if __name__ == "__main__":
    llm = get_llm()

    reply = llm.invoke([
        (
            "system",
            "You are a patient teacher who explains AI "
            "concepts to absolute beginners."
        ),
        (
            "human",
            "Explain what an LLM is in 3 short lines."
        ),
    ])

    print(reply.content)
