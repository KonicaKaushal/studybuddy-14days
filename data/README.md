## Day 8 – Document Loading and Summarisation

StudyBuddy can now load study material from PDFs and text files and generate summaries using LangChain.

### New Features
- PDF and TXT document loading
- Document metadata inspection
- Stuff summarisation for short documents
- Map-Reduce summarisation for longer material
- Streamlit button for summarising study notes

### New Files
- `studybuddy/loaders.py`
- `daily/day08.md`

### Example Data
The `data/` folder contains small public documents used for testing document loading and summarisation.

### How It Works
1. Load documents from the data folder.
2. Extract text and metadata.
3. Select a summarisation method.
4. Generate and display the summary.
