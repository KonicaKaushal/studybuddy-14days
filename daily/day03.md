# Day 3 – Open and Closed Models: Groq, Ollama and LangChain

**Date:** 23 December 2026

**Challenge:** 14 Days of AI Agents – Indian Data Club × Codebasics

## What I Learned

- Open-weight models provide access to model weights under specific licenses, while closed models are typically accessed through provider APIs.
- Groq provides cloud-based LLM inference.
- Ollama allows language models to run locally on my computer.
- Local models can offer greater data control, while cloud models provide managed inference without requiring local model hardware.
- LangChain provides a common interface for different LLM providers.
- LangGraph supports stateful workflows and agent applications.
- LangSmith supports tracing, evaluation, and debugging.

## Model Comparison

| Model | Type | Response Time | Quality (1–5) | Observation |
|---|---|---|---|---|
| Groq Large | Cloud | [Actual time] | [Score] | [Observation] |
| Groq Small | Cloud | [Actual time] | [Score] | [Observation] |
| Ollama Llama 3.2 | Local | [Actual time] | [Score] | [Observation] |

## Prompts Tested

1. What is Generative AI? Explain in one line.
2. Explain an AI Agent using a cricket example.
3. What is the difference between AI and ML? Give two points.

## StudyBuddy Project Progress

Updated `get_llm()` to support multiple model providers using the LLM_PROVIDER environment variable.

StudyBuddy can now switch between Groq and Ollama without changing the rest of the application's model invocation code.

## Files Added or Updated

- studybuddy/llm.py
- requirements.txt
- daily/day03.md

## My Model Choice

**Selected model:** [Your chosen model]

**Reason:** [Explain based on your actual results, speed, answer quality, privacy, and availability.]

## Key Takeaway

LangChain allows me to switch between different LLM providers using a common interface, making AI applications more flexible and easier to maintain.

#14DaysOfAIAgents #GenerativeAI #LLM
