
import time
from studybuddy.llm import get_llm
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()

models = {
    "Groq Large": ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.3
    ),
    "Groq Small": ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.3
    ),
    "Ollama Local": ChatOllama(
        model="llama3.2",
        temperature=0.3
    )
}

prompts = [
    "What is Generative AI? Explain in one line.",
    "Explain an AI Agent using a cricket example.",
    "What is the difference between AI and ML? Give two points."
]

for model_name, model in models.items():
    print(f"\n===== {model_name} =====")

    for prompt in prompts:
        start = time.time()

        try:
            response = model.invoke(prompt)
            elapsed = time.time() - start

            print(f"\nPrompt: {prompt}")
            print(f"Time: {elapsed:.2f} seconds")
            print(f"Answer: {response.content}")

        except Exception as error:
            print(f"Error: {error}")
