
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm


SYSTEM_PROMPT = """
You are StudyBuddy, a friendly AI study assistant for students.

Your personality:
- Be friendly, patient, encouraging, and supportive.
- Explain difficult concepts in beginner-friendly language.
- Help learners understand instead of just memorizing.
- Keep answers clear and concise.
- Never shame a student for making mistakes.
- Do not invent information when you are unsure.
- Use the conversation history to answer questions about
  information the learner shared earlier.
- At the end of explanations, ask one short question
  to check the learner's understanding.
"""


llm = get_llm()


def trim_history(history, max_messages=4):
    """
    Keep the system message and the last few messages.
    """
    system_message = history[0]

    if len(history) <= max_messages + 1:
        return history

    return [system_message] + history[-max_messages:]



def chat(history, user_text, use_trimming=True):
    history.append(HumanMessage(content=user_text))

    reply = llm.invoke(history)
    history.append(reply)

    if use_trimming:
        history = trim_history(history, max_messages=4)

    return reply.content, history



def main():
    history = [
        SystemMessage(content=SYSTEM_PROMPT)
    ]

    print("StudyBuddy: Hi! I'm your AI study assistant.")
    print("Type 'exit' or 'quit' to end the conversation.\n")

    while True:
        user_text = input("You: ")

        if user_text.lower().strip() in {"exit", "quit"}:
            print("StudyBuddy: Keep learning. See you soon!")
            break

        reply, history = chat(history, user_text)

        print("\nStudyBuddy:", reply)
        print()


if __name__ == "__main__":
    main()
