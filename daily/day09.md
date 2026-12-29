
# Day 9 - Split Text and Turn It Into Embeddings

**Date:** 29 December 2026  
**Challenge:** 14 Days of AI Agents  
**Project:** StudyBuddy - AI Study Assistant

## What I Learned

- Why documents are split into smaller chunks for retrieval.
- How RecursiveCharacterTextSplitter preserves text boundaries.
- How chunk size and overlap affect document splitting.
- What embeddings are and how they represent text numerically.
- How cosine similarity compares embedding vectors.
- How Hugging Face embeddings can run locally.

## Implementation

Created `studybuddy/kb.py` with:

- `split_docs(docs)` to split documents into chunks.
- `get_embeddings()` to load the local embedding model.
- Tests for chunk sizes 300, 1000 and 2000 characters.

Embedding model:

`sentence-transformers/all-MiniLM-L6-v2`

## Chunk Size Experiment

| Chunk Size | Number of Chunks | Observations |
|---|---:|---|
| 300 | Fill your result | Fill your observation |
| 1000 | Fill your result | Fill your observation |
| 2000 | Fill your result | Fill your observation |

### Selected Chunk Size

**Chosen:** 1000 characters  
**Overlap:** 200 characters

**Reason:** Fill in your reason based on the experiment.

## Embedding Experiment

Tested six sentences using local Hugging Face embeddings and cosine similarity.

| Sentence Pair | Similarity Score | Related / Unrelated |
|---|---:|---|
| Pair 1 | Fill result | Fill result |
| Pair 2 | Fill result | Fill result |
| Pair 3 | Fill result | Fill result |
| Pair 4 | Fill result | Fill result |
| Pair 5 | Fill result | Fill result |
| Pair 6 | Fill result | Fill result |

## Observation

- Did related sentences score higher?
- Which pair produced a surprising score?
- Did smaller chunks preserve useful context?
- What did I learn about semantic similarity?

## Files Added

- `studybuddy/kb.py`
- `test_day09.py`
- `test_embeddings.py`

## Next Step

Use embeddings to search the knowledge base and retrieve relevant chunks for StudyBuddy answers.
