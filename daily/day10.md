
# Day 10 - Vector Stores and Retrievers

**Date:** 30 December 2026
**Challenge:** 14 Days of AI Agents
**Project:** StudyBuddy - AI Study Assistant

## What I Learned

- What vector stores and vector databases do.
- How Chroma stores text, embeddings, and metadata.
- How semantic search finds passages based on meaning.
- How persistent storage prevents repeated indexing.
- How retrievers return relevant chunks.
- How k controls the number of retrieved passages.
- How MMR selects relevant but diverse passages.

## Implementation

Created and updated `studybuddy/kb.py`.

Functions:

- `split_docs(docs)`
- `get_embeddings()`
- `build_index()`
- `get_retriever(k=4, search_type="similarity")`

Vector store: Chroma

Embedding model: sentence-transformers/all-MiniLM-L6-v2

Persistence directory: `./chroma_db`

## Five Retrieval Questions

| Question | Correct Passage Retrieved? | Source | Page |
|---|---|---|---|
| Question 1 | Yes / No | Fill result | Fill result |
| Question 2 | Yes / No | Fill result | Fill result |
| Question 3 | Yes / No | Fill result | Fill result |
| Question 4 | Yes / No | Fill result | Fill result |
| Question 5 | Yes / No | Fill result | Fill result |

**Correct retrievals:** __ / 5

## Retrieval Comparison

| Method | Relevant? | Repetitive? | Observation |
|---|---|---|---|
| Similarity k=2 | Fill result | Fill result | Fill result |
| Similarity k=6 | Fill result | Fill result | Fill result |
| MMR k=6 | Fill result | Fill result | Fill result |

## Observation

- Did semantic search retrieve useful passages?
- Did k=6 improve the context over k=2?
- Did MMR reduce repetitive results?
- Which question produced the most surprising retrieval?
- How did the retrieved passage compare with keyword search?

## Files Added or Updated

- `studybuddy/kb.py`
- `test_day10.py`
- `compare_retrieval.py`
- `daily/day10.md`
- `requirements.txt`
- `.gitignore`

## Next Step

Use retrieved document chunks as context for an LLM to build a Retrieval-Augmented Generation (RAG) question-answering system.
