from db.vector_store import store_embedding

def embed_and_store(chunks, source):
    for i, chunk in enumerate(chunks):
        metadata = {"source": source, "chunk_id": i}
        store_embedding(chunk, metadata)
