"""Chroma persistent vector store."""
import chromadb

_client = chromadb.PersistentClient(path="./chroma_db")
collection = _client.get_or_create_collection("docs")
