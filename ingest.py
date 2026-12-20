from chunker import load_and_chunk_docs
import ollama
import chromadb

def ingest_docs():
    chunks = load_and_chunk_docs()
    if not chunks:
        print("No chunks found. Check your /docs directory and chunker.py")
        return

    client = chromadb.PersistentClient(path="./chroma_db")

    collection = client.get_or_create_collection(name='gdd_rules')

    ids=[]
    embeddings=[]
    documents=[]
    metadatas = []

    for chunk in chunks:
        response = ollama.embed(model='nomic-embed-text', input=chunk['text'])
        vector = response["embeddings"][0]

        ids.append(chunk['id'])
        embeddings.append(vector)
        documents.append(chunk['text'])
        metadatas.append({"source": chunk["source"]})

        collection.upsert(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )
    print(f"Ingestion complete. Total records in 'gdd_rules': {collection.count()}")

if __name__ == '__main__':
    ingest_docs()