import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(temperature=0.3):
    """Return an LLM based on the configured provider."""

    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        return ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=temperature
        )

    elif provider == "ollama":
        return ChatOllama(
            model="llama3.2:3b",
            temperature=temperature
        )

    else:
        raise ValueError(
            f"Unsupported LLM provider: {provider}"
        )


if __name__ == "__main__":
    llm = get_llm()

    reply = llm.invoke(
        "Explain Generative AI in 3 simple lines."
    )

    print(reply.content)