
from llm import get_llm

question = "Explain Artificial Intelligence in 3 short lines."

# Experiment 1: Different personalities
personalities = [
    "You are a patient teacher who explains to beginners.",
    "You are a strict examiner who gives precise answers.",
    "You are a cricket fan who explains everything using cricket."
]

print("===== DIFFERENT PERSONALITIES =====")

for personality in personalities:
    llm = get_llm(temperature=0.3)

    reply = llm.invoke([
        ("system", personality),
        ("human", question)
    ])

    print("\nPersonality:", personality)
    print(reply.content)


# Experiment 2: Different temperatures
print("\n===== DIFFERENT TEMPERATURES =====")

for temp in [0, 1]:
    llm = get_llm(temperature=temp)

    reply = llm.invoke([
        ("human", question)
    ])

    print(f"\nTemperature: {temp}")
    print(reply.content)
