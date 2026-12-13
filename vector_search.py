import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
documents = [
    "Python is a programming language.",
    "FastAPI builds REST APIs.",
    "RAG combines retrieval and generation.",
    "FAISS searches vector embeddings."
]
vectors = model.encode(documents)
vectors = np.array(
    vectors,
    dtype="float32"
)
faiss.normalize_L2(vectors)

dimension = vectors.shape[1]

index = faiss.IndexFlatIP(dimension)

index.add(vectors)
query = "How can I build REST APIs?"
query_vector = model.encode([query])
query_vector = np.array(query_vector, dtype="float32")
faiss.normalize_L2(query_vector)

scores, indices = index.search(query_vector, k=2)
for i, score in zip(indices[0], scores[0]):
    print("Document:", documents[i])
    print("Similarity:", score)