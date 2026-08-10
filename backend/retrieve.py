"""Embed query -> top-k from Chroma."""
from llm import embed
from store import collection

def retrieve(question: str, k: int = 5) -> list[dict]:
    q_emb = embed([question])[0]
    res = collection.query(query_embeddings=[q_emb], n_results=k)
    docs = res.get("documents", [[]])[0]
    metas = res.get("metadatas", [[]])[0]
    dists = res.get("distances", [[]])[0]
    # TODO(you) W4: add a cross-encoder reranker over these candidates.
    return [{"text": d, 
             "source": m.get("source"), 
             "chunk_index": m.get("chunk_index"),
             "distance": dist}
            for d, m, dist in zip(docs, metas, dists)]
