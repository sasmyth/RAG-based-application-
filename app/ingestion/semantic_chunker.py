#from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from app.rag.vector_store import model  # reuse the same model instance

# load model once
#model = SentenceTransformer("all-MiniLM-L6-v2")


def semantic_chunk(paragraphs, threshold=0.7):
    if not paragraphs:
        return []

    chunks = []
    current_chunk = [paragraphs[0]]

    for i in range(1, len(paragraphs)):
        prev = current_chunk[-1]
        curr = paragraphs[i]

        emb_prev = model.encode(prev)
        emb_curr = model.encode(curr)

        similarity = cosine_similarity([emb_prev], [emb_curr])[0][0]

        print(f"Similarity {i-1}-{i}: {similarity:.2f}")  # debug

        if similarity > threshold:
            current_chunk.append(curr)
        else:
            chunks.append(" ".join(current_chunk))
            current_chunk = [curr]

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks