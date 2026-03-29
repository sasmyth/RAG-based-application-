from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle

# load model once
model = SentenceTransformer("BAAI/bge-base-en-v1.5")


def create_vector_store(chunks):
    print("Creating embeddings...")

    embeddings = model.encode(chunks)

    # convert to numpy array
    embeddings = np.array(embeddings).astype("float32")

    # create FAISS index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    print("FAISS index created.")

    return index, embeddings




# load model once


def search(query, index, chunks, k=3):
    query_embedding = model.encode([query]).astype("float32")

    distances, indices = index.search(query_embedding, k)

    results = []

    for i in indices[0]:
        results.append(chunks[i])

    return results,distances[0] 




def save_index(index, chunks, index_path="faiss_index.bin", chunks_path="chunks.pkl"):
    faiss.write_index(index, index_path)

    with open(chunks_path, "wb") as f:
        pickle.dump(chunks, f)


def load_index(index_path="faiss_index.bin", chunks_path="chunks.pkl"):
    index = faiss.read_index(index_path)

    with open(chunks_path, "rb") as f:
        chunks = pickle.load(f)

    return index, chunks