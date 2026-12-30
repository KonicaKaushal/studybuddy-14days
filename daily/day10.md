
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
| Question 1 | Yes | data\my_notes.pdf | 4 |
| Question 2 | Yes | data\my_notes.pdf | 4 |
| Question 3 | No | data\my_notes.pdf | 0 |
| Question 4 | Yes | data\my_notes.pdf | 4 |
| Question 5 | Yes | data\my_notes.pdf | 4 |

**Correct retrievals:** 4 / 5

## Files Added or Updated

- `studybuddy/kb.py`
- `test_day10.py`
- `compare_retrieval.py`
- `daily/day10.md`
- `requirements.txt`
- `.gitignore`

## Next Step

Use retrieved document chunks as context for an LLM to build a Retrieval-Augmented Generation (RAG) question-answering system.
