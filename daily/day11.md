
# Day 11 - Build a RAG Chatbot With Sources

**Date:** 31 December 2026  
**Challenge:** 14 Days of AI Agents  
**Project:** StudyBuddy - AI Study Assistant v0.2

## What I Learned

- Difference between closed-book LLMs and RAG.
- The three RAG steps: Retrieve, Augment, Generate.
- How retrieved document chunks become context for an LLM.
- Grounding responses in documents.
- Showing file and page citations.
- Handling questions that my notes cannot answer.

## Implementation

Created `studybuddy/rag.py` with:

- A Chroma retriever.
- Context formatting with source metadata.
- A grounding prompt.
- A RAG chain using LangChain LCEL.

Updated `app.py` with:

- Ask my notes mode.
- RAG-powered question answering.
- Expandable retrieved sources.
- File and page information.

## Five Answerable Questions

| Question | Correct Answer? | Source | Page |
|---|---|---|---|
| Question 1 | Yes / No | Fill result | Fill result |
| Question 2 | Yes / No | Fill result | Fill result |
| Question 3 | Yes / No | Fill result | Fill result |
| Question 4 | Yes / No | Fill result | Fill result |
| Question 5 | Yes / No | Fill result | Fill result |

## Two Unanswerable Questions

| Question | Said "I don't know"? | Observation |
|---|---|---|
| Question 1 | Yes / No | Fill result |
| Question 2 | Yes / No | Fill result |

## RAG Evaluation

- Were answers grounded in retrieved passages?
- Did sources point to the correct files and pages?
- Did the model avoid unsupported answers?
- Which question produced the weakest retrieval?
- What changes improved the answer quality?

## Files Added or Updated

- `studybuddy/rag.py`
- `app.py`
- `test_day11.py`
- `daily/day11.md`

## Project Milestone

StudyBuddy v0.2 now supports question answering from personal notes using Retrieval-Augmented Generation.

## Next Step

Improve StudyBuddy with conversation history, document-grounded follow-up questions, and more advanced retrieval techniques.