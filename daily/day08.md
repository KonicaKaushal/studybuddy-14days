# Day 8 – Load Your Documents and Summarise Them

## What I Learned
- LangChain Documents contain `page_content` and `metadata`.
- Document loaders can extract text from PDFs, web pages, and text files.
- Stuff summarisation puts all text into one prompt.
- Map-Reduce summarisation summarises smaller parts before creating a final summary.
- Long documents may exceed model context limits, so chunking is useful.

## What I Built
- `studybuddy/loaders.py` with `load_all(folder)`.
- PDF and TXT document loading.
- `summarise_chain` using LangChain prompt templates.
- Stuff summarisation for short material.
- Map-Reduce summarisation for longer documents.
- A Streamlit button to summarise my study notes.

## Document Loading Results

| Document | Number of Documents | Metadata |
|---|---|---|
| PDF | 5 | data/my_notes.pdf |
| Web page | 1 | https://en.wikipedia.org/wiki/Large_language_model |
| TXT | 1 | data/topic_notes.txt |


## Key Takeaway
Document loading allows StudyBuddy to use external study material. Stuff is simple for short text, while Map-Reduce is useful for longer documents that need chunking.

## Challenge
14 Days of AI Agents – Day 8  
Organized by Indian Data Club and Codebasics.
