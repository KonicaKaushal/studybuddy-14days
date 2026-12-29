
from studybuddy.loaders import load_all
from studybuddy.kb import split_docs

docs = load_all("data")

for size in [300, 1000, 2000]:
    chunks = split_docs(
        docs,
        chunk_size=size,
        chunk_overlap=200
    )

    print("\n" + "=" * 50)
    print("CHUNK SIZE:", size)
    print("TOTAL CHUNKS:", len(chunks))

    for i, chunk in enumerate(chunks[:3]):
        print(f"\nChunk {i + 1}")
        print(chunk.page_content)
        print("-" * 40)
