import array
import sys
from sentence_transformers import SentenceTransformer
from db import get_connection

model = SentenceTransformer("all-MiniLM-L6-v2")

def search(question, k=3):
    q_vec = array.array("f", model.encode(question, normalize_embeddings=True))
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT source, chunk_text,
                   VECTOR_DISTANCE(embedding, :q, COSINE) AS distance
            FROM doc_chunks
            ORDER BY distance                 -- smaller distance = more similar
            FETCH FIRST :k ROWS ONLY""", q=q_vec, k=k)
        return cur.fetchall()

if __name__ == "__main__":
    for source, text, dist in search(" ".join(sys.argv[1:])):
        print(f"{source}  (distance {dist:.3f})\n  {text[:120]}...\n")
