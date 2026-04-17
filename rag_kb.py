from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

def load_kb():
    with open("data/kb_articles.txt", "r") as f:
        docs = f.readlines()
    return docs


def get_kb_solution(query):
    docs = load_kb()
    doc_embeddings = model.encode(docs)
    query_embedding = model.encode([query])

    similarities = cosine_similarity(query_embedding, doc_embeddings)[0]
    best_idx = np.argmax(similarities)

    return docs[best_idx]