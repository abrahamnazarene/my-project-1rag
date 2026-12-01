import os
import chromadb

client = chromadb.PersistentClient(path="db")
collection = client.get_or_create_collection("docs")

def chunk_text(text, size=800, overlap=100):
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks

for filename in os.listdir("docs"):
    if filename.endswith(".txt"):
        with open(os.path.join("docs", filename), encoding="utf-8") as f:
            text = f.read()
        for i, chunk in enumerate(chunk_text(text)):
            collection.upsert(
                documents=[chunk],
                ids=[f"{filename}-{i}"],
                metadatas=[{"source": filename}],
            )
        print("Loaded", filename)

print("Done!")