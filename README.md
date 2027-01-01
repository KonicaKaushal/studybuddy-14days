# studybuddy-14days
Building an AI-powered Study Assistant through the 14 Days of AI Agents challenge
StudyBuddy is an AI-powered study assistant being developed as part of the 14 Days of AI Agents challenge organized by Indian Data Club in collaboration with Codebasics.
The goal is to build an intelligent learning assistant that can explain concepts, generate quizzes and flashcards, remember conversations, summarize study materials, retrieve relevant information from documents, and answer questions using a Retrieval-Augmented Generation (RAG) system.
Over 14 days, I will explore Generative AI, Large Language Models (LLMs), Prompt Engineering, LangChain, AI Workflows, RAG, Vector Databases, and AI Agents while gradually building StudyBuddy.
Final Goal: Build a functional AI Study Assistant capable of understanding study materials, retrieving relevant information, generating useful responses, and performing AI-powered learning tasks. This repository documents my daily learning, experiments, implementations, and progress throughout the challenge.
#14DaysOfAIAgents #GenerativeAI #AI

# StudyBuddy – AI Study Assistant

StudyBuddy is a beginner-friendly AI study assistant built using Python, LangChain, Groq/Ollama, and Streamlit as part of the 14 Days of AI Agents challenge.

## Features

- AI Chat with conversation history
- Topic explanations with revision points
- AI-generated flashcards
- Friendly student-focused AI persona
- Browser-based user interface

## Tech Stack

- Python
- LangChain
- Groq / Ollama
- Pydantic
- Streamlit

## Run Locally

Clone the repository:

```bash
git clone [YOUR REPOSITORY LINK]
cd studybuddy-14days
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your API key and provider settings as required by `studybuddy/llm.py`.

Run the app:

```bash
streamlit run app.py
```

## Project Progress

- Day 1: Project planning and GitHub setup
- Day 2: First LLM call
- Day 3: Cloud and local model comparison
- Day 4: Prompt templates and chains
- Day 5: Structured flashcards and quizzes
- Day 6: Chatbot conversation memory
- Day 7: StudyBuddy Streamlit Web App v0.1

## Screenshots

Add your app screenshot here.

## Future Improvements

- PDF and document question answering
- Persistent conversation memory
- RAG-based study notes
- Interactive quiz interface
- Agent-based workflows


## StudyBuddy v0.2 - RAG Chatbot

StudyBuddy now supports Retrieval-Augmented Generation (RAG).

### Features

- Load PDF and TXT study notes
- Split documents into chunks
- Generate local Hugging Face embeddings
- Store chunks in Chroma
- Retrieve relevant passages using semantic search
- Generate grounded answers using Groq or Ollama
- Display sources and page references
- Respond when information is missing from the notes

### Run the App

```bash
pip install -r requirements.txt
streamlit run app.py
```

Select **Ask my notes** to query your personal knowledge base.


## Day 12 - n8n Introduction

Built my first visual AI workflow using n8n.

### Workflow: StudyBuddy Wikipedia AI Summarizer

**Nodes:**
1. Manual Trigger
2. HTTP Request
3. Edit Fields
4. Basic LLM Chain
5. Groq Chat Model (sub-node)

### Features

- Fetches an article using the Wikipedia API.
- Extracts title and article text using expressions.
- Sends the content to a Groq LLM.
- Generates three beginner-friendly study points.
- Uses n8n credentials for API authentication.

### Workflow Screenshot

![StudyBuddy n8n Workflow](screenshots/day12-workflow.png)

### Workflow Export

`n8n/day12-intro-workflow.json`
