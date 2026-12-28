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

## Future Improvements

- PDF and document question answering
- Persistent conversation memory
- RAG-based study notes
- Interactive quiz interface
- Agent-based workflows
