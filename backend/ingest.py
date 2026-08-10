"""Parse -> chunk -> embed -> store."""
import uuid
import fitz  # PyMuPDF
from llm import embed
from store import collection
import tiktoken

def parse(data: bytes, filename: str) -> str:
    if filename.lower().endswith(".pdf"):
        doc = fitz.open(stream=data, filetype="pdf")
        return "\n".join(page.get_text() for page in doc)
    return data.decode("utf-8", errors="ignore")

def chunk(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    # TODO(you) W2: replace naive fixed-size split with token-based + overlap.
    chunks = []
    enc = tiktoken.get_encoding("cl100k_base")
    tokens = enc.encode(text)
    start = 0
    while start < len(tokens):
        chunk = enc.decode(tokens[start : start + chunk_size])
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks
    
    

def ingest(data: bytes, filename: str) -> int:
    chunks = chunk(parse(data, filename))
    if not chunks:
        return 0
    embeddings = embed(chunks)
    collection.add(
        ids=[str(uuid.uuid4()) for _ in chunks],
        documents=chunks,
        embeddings=embeddings,
        metadatas=[{"source": filename, "chunk_index": i} for i, _ in enumerate(chunks)],
    )
    return len(chunks)
