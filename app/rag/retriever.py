from app.rag.vector_store import create_vector_store, search
from app.models.llm import call_llm


from sentence_transformers import CrossEncoder

# load once
reranker = CrossEncoder("BAAI/bge-reranker-base")

def generate_answer(query, index, chunks):
    results = search(query, index, chunks)
    
    
    
   # Step 1: get more results
    results, distances = search(query, index, chunks, k=10)

# Step 2: create pairs
    pairs = [(query, r["text"]) for r in results]

# Step 3: score using reranker
    scores = reranker.predict(pairs)

# Step 4: sort by score
    reranked = sorted(zip(results, scores), key=lambda x: x[1], reverse=True)

# Step 5: pick top 3
    top_results = [r[0] for r in reranked[:3]]

# Step 6: build context
    context = "\n\n".join(
    [f"[Source: {r['source']}]\n{r['text']}" for r in top_results]
)
    
    prompt = f"""
You are a strict question-answering system.

Rules:
1. Use ONLY the provided context.
2. If the answer is NOT explicitly in the context, say:
   "I don't know based on the provided notes."
3. Do NOT use prior knowledge.
4. Do NOT make assumptions.
5. Answer in 2-3 lines maximum.

Context:
{context}

Question:
{query}

Answer:
"""
    
    response = call_llm(prompt)
    
    print("answer:",response)