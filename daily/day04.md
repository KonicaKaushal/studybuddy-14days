# Day 4 – Prompt Templates and My First AI Chain

**Date:** 24 December 2026

**Challenge:** 14 Days of AI Agents – Indian Data Club × Codebasics

## What I Learned

- Prompt templates allow reusable prompts with variables such as topic and learning level.
- LangChain Expression Language (LCEL) connects components using the pipe operator.
- StrOutputParser converts model responses into plain text.
- Workflows follow predefined steps, while agents can make decisions about which actions to take.
- The batch() method allows multiple inputs to be processed through the same chain.

## Chain 1: explain_chain

Created a reusable chain that explains a topic based on the learner's level.

**Input:**
- Topic: Embeddings
- Level: College

**Output:**
In simple terms, embeddings are a way to represent words or objects as numerical vectors in a high-dimensional space. This allows computers to understand the meaning of these words or objects, even if they're not explicitly defined.

## Chain 2: study_chain

Created a two-step workflow:

1. Generate an explanation of the topic.
2. Convert the explanation into three revision bullet points.

**Revision Points:**
In simple terms, embeddings are a way to represent words or objects as numerical vectors in a high-dimensional space. This allows computers to understand the meaning of words or objects in a more abstract way.

## Batch Experiment

| Topic | Status | Observation |
|---|---|---|
| Tokens | Tested | Tokens are small units of data representing something of value, like digital coins that can be traded or exchanged. |
| Temperature | Tested | Temperature is a measure of how hot or cold something is, related to the energy of its tiny particles. |
| Context Window | Tested | A Context Window is a small, separate area on a screen for typing or interacting with a website, application, or document. |

## Workflow vs Agent

A workflow follows predefined steps designed by the developer, whereas an agent can decide which steps or tools to use based on its goal.

## StudyBuddy Project Progress

Added studybuddy/chains.py with reusable explanation and revision chains.

StudyBuddy can now explain topics and convert its explanations into revision notes using a structured AI workflow.

## Key Takeaway

Prompt templates and LCEL make AI applications reusable, structured, and easier to maintain.

#14DaysOfAIAgents #GenerativeAI #LangChain
