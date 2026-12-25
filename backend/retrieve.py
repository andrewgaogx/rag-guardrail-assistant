"""Embed query -> top-k from Chroma."""
from llm import embed
from store import collection

def retrieve(question: str, k: int = 5) -> list[dict]:
    q_emb = embed([question])[0]
    res = collection.query(query_embeddings=[q_emb], n_results=k)
    docs = res.get("documents", [[]])[0]
    metas = res.get("metadatas", [[]])[0]
    dists = res.get("distances", [[]])[0]
    return [{
        "id": i,
        "text": d, 
        "source": m.get("source"), 
        "chunk_index": m.get("chunk_index"),
        "distance": dist}
        for i, (d, m, dist) in enumerate(zip(docs, metas, dists), start=1)]
