import array
from pathlib import Path
from sentence_transformers import SentenceTransformer
from db import get_connection

model = SentenceTransformer("all-MiniLM-L6-v2")    # local embedding model, 384 dims

def chunk_text(text, size=500, overlap=100):
    # ~500-character chunks overlapping by 100, so boundary facts aren't lost
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks

rows = []
for path in sorted(Path("data").glob("*.md")):
    for i, chunk in enumerate(chunk_text(path.read_text())):
        vec = model.encode(chunk, normalize_embeddings=True)
        rows.append((path.name, i, chunk, array.array("f", vec)))

with get_connection() as conn:
    cur = conn.cursor()
    cur.executemany(
        "INSERT INTO doc_chunks (source, chunk_no, chunk_text, embedding) "
        "VALUES (:1, :2, :3, :4)", rows)
    conn.commit()
    print(f"Inserted {len(rows)} chunks")
