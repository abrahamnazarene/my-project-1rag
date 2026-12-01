import time
import chromadb
from google import genai

MODEL = "gemini-3.8-flash"   # if the name stops working later, change it here

collection = chromadb.PersistentClient(path="db").get_collection("docs")
client = genai.Client()

def generate_answer(context, question):
    prompt = (
        "Answer the question using only the context below. "
        "If the answer is not in the context, say you don't know.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}"
    )
    for attempt in range(3):
        try:
            response = client.models.generate_content(model=MODEL, contents=prompt)
            return response.text
        except Exception as e:
            print(f"  (Problem reaching Gemini: {type(e).__name__}. Trying again...)")
            time.sleep(3)
    return "Sorry, I couldn't reach Gemini. Check your internet and try again."

while True:
    question = input("\nAsk something (or type 'quit'): ").strip()
    if question.lower() == "quit":
        break
    if not question:
        continue   # ignore empty input

    # 1. Retrieval: find the 4 most relevant chunks (on your laptop)
    results = collection.query(query_texts=[question], n_results=4)
    context = "\n\n".join(results["documents"][0])
    sources = {m["source"] for m in results["metadatas"][0]}

    # 2. Generation: send the question and chunks to Gemini
    print("\n" + generate_answer(context, question))
    print("Sources:", ", ".join(sources))