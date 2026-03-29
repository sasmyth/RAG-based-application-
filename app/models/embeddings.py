from sentence_transformers import SentenceTransformer

# load model
model = SentenceTransformer("BAAI/bge-base-en-v1.5")

# example text
text = "r stands for Retrieval Augmented Generation."

embedding = model.encode(text)

print("Embedding size:", len(embedding))
print("First 10 values:", embedding[:10])