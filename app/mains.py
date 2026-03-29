import os
import faiss
import json

from tkinter import Tk, filedialog

from app.rag.vector_store import load_index, save_index
from app.ingestion.cleaners.text_cleaner import (
    extract_layout, build_text, clean_text, parse_paragraphs
)
from app.ingestion.semantic_chunker import semantic_chunk
from app.rag.vector_store import create_vector_store
from app.rag.retriever import generate_answer
from app.rag.vector_store import model   # ⚠️ use existing model from your file
from app.stats import show_graph
#from app.rag.feedback 

# -----------------------------
# STEP 1: LOAD EXISTING INDEX (if present)
# -----------------------------
if os.path.exists("faiss_index.bin"):
    index, chunks = load_index()
    print("✅ Loaded existing index.")
else:
    index, chunks = None, []
    print("⚠️ No existing index found.")


# -----------------------------
# STEP 2: ASK USER TO ADD DOCS
# -----------------------------
choice = input("\nDo you want to add documents? (yes/no): ").lower()


if choice == "yes":
    print("📂 Opening file explorer...")

    root = Tk()
    root.withdraw()

    file_paths = filedialog.askopenfilenames(
        title="Select PDF files",
        filetypes=[("PDF files", "*.pdf")]
    )

    new_chunks = []

    for path in file_paths:
        print(f"\nProcessing: {path}")

        elements = extract_layout(path)
        raw_text = build_text(elements)
        cleaned_text = clean_text(raw_text)
        paragraphs = parse_paragraphs(cleaned_text)
        chunks_temp = semantic_chunk(paragraphs)

        # store with metadata
        for chunk in chunks_temp:
            new_chunks.append({
                "text": chunk,
                "source": os.path.basename(path)
            })

    if len(new_chunks) == 0:
        print("⚠️ No content extracted.")
    else:
        texts = [c["text"] for c in new_chunks]

        # 🔥 use SAME model (no duplication)
        embeddings = model.encode(texts)
        embeddings = embeddings.astype("float32")

        # First time (no index)
        if index is None:
            dimension = embeddings.shape[1]
            index = faiss.IndexFlatL2(dimension)
            index.add(embeddings)
            chunks = new_chunks

        # Add to existing index
        else:
            index.add(embeddings)
            chunks.extend(new_chunks)

        # 🔥 SAVE ONLY AFTER UPDATE
        save_index(index, chunks)
        print("✅ Documents added and index updated.")


# -----------------------------
# STEP 3: SAFETY CHECK
# -----------------------------
if index is None:
    print("❌ No data available. Please add documents first.")
    exit()


# -----------------------------
# STEP 4: CHAT LOOP
# -----------------------------
print("\n🤖 RAG Chatbot Ready!")

while True:
    query = input("\nAsk something (type 'exit' to quit): ")

    if query.lower() == "exit":
        break

    if query.lower() == "graph":
        show_graph()
        continue

    generate_answer(query, index, chunks)


    rating = input("Rate the answer (0-100): ")

    try:
        rating = int(rating)
    except:
        print("Invalid input")
        rating = None


    
    if rating is not None:

        feedback_entry = {
            "question": query,
            "rating": rating
        }

        with open("app/rag/feedback.json", "r") as f:  # json->python list -> isme append kra -> json me wapis save kra
            data = json.load(f)

        data.append(feedback_entry)

        with open("app/rag/feedback.json", "w") as f:
            json.dump(data, f, indent=4)