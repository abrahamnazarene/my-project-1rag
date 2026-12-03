# AskMyDocs: A Document Question-Answering Assistant

## What it is

AskMyDocs is a small AI assistant that answers questions from my own text files instead of from general knowledge. I ask something like "How long does delivery take?" and it finds the right part of my document and writes a clear answer. If the answer isn't in the document, it says it doesn't know instead of making something up.

I built it to understand how RAG (Retrieval-Augmented Generation) works, since I had only seen it in YouTube videos and didn't know where to start.

## How it works

1. **Ingest.** A script reads my `.txt` files, splits them into chunks of about 800 characters (with a little overlap so sentences aren't cut in half), and stores them in a local vector database.
2. **Retrieve.** When I ask a question, the database finds the 4 chunks most similar in meaning to it. This runs on my laptop and costs nothing.
3. **Generate.** The question and those chunks are sent to Gemini, with the instruction to answer only from that text. Gemini writes the answer.
4. **Show the source.** The assistant prints which file the information came from.

I also added retry handling so a dropped connection doesn't crash the program, and it ignores empty input.

## Tech stack

- Python 3.12
- ChromaDB, a local vector database that also handles the embeddings
- Google Gemini API (`gemini-3.8-flash`) through the `google-genai` library
- Virtual environment (venv) and pip for managing dependencies
- PowerShell and Notepad for running and editing everything on Windows

## Project structure

```
my-rag-assistant/
├── docs/              # your .txt files go here
├── ingest.py          # reads documents and builds the vector database
├── ask.py             # asks questions and gets answers
├── test_gemini.py     # quick test that the Gemini API works
└── requirements.txt   # Python dependencies
```

## How to run

1. Clone the repository and open the folder:
   ```
   git clone https://github.com/abrahamnazarene/my-project-1rag.git
   cd my-project-1rag
   ```
2. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Add your own Gemini API key (you can get one free from Google AI Studio).
5. Put your `.txt` files in the `docs` folder, then build the database:
   ```
   python ingest.py
   ```
6. Start asking questions:
   ```
   python ask.py
   ```
