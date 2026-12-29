
import numpy as np

from studybuddy.kb import get_embeddings


sentences = [
    "Machine learning helps computers learn patterns from data.",
    "AI models improve by training on examples.",
    "Neural networks are used to learn complex patterns.",
    "I enjoy playing cricket with my friends.",
    "The tax filing deadline is approaching.",
    "Bananas grow in tropical climates."
]

embeddings = get_embeddings()

vectors = embeddings.embed_documents(sentences)


def cosine(x, y):
    x = np.array(x)
    y = np.array(y)

    denominator = np.linalg.norm(x) * np.linalg.norm(y)

    if denominator == 0:
        return 0.0

    return np.dot(x, y) / denominator


print("\nCOSINE SIMILARITY SCORES\n")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):
        score = cosine(vectors[i], vectors[j])

        print(f"\nSentence {i + 1}: {sentences[i]}")
        print(f"Sentence {j + 1}: {sentences[j]}")
        print(f"Similarity: {score:.4f}")

