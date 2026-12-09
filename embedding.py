from sentence_transformers import SentenceTransformer
import numpy as np
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)
documents = [
    "Python is a programming language.",
    "FastAPI is used to build APIs.",
    "RAG combines retrieval with generation.",
    "FAISS performs vector similarity search."
]
embeddings = model.encode(documents)
print("Shape:", embeddings.shape)
print(embeddings)