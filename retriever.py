import chromadb
import ollama

def retrieve_rules(question: str, top_k: int = 2) -> list[dict]:
    client = chromadb.PersistentClient(path="./chroma_db")
    collection = client.get_collection(name='gdd_rules')

    response = ollama.embed(model='nomic-embed-text', input=question)
    query_vector = response['embeddings'][0]

    results = collection.query(
        query_embeddings=[query_vector],
        n_results=top_k
    )

    matches = []
    for doc, meta, dist in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
        
    ):
        matches.append(
            {"source": meta["source"],
            "distance": round(dist,4),
            "text": doc}
        )
    return matches

if __name__ == '__main__':
    test_query = "What's the amount of energy I need to dash mid air?"
    hits = retrieve_rules(test_query)

    print(f"Query: {test_query}\n")
    for i, hit in enumerate(hits, start=1):
        print(f"Rank #{i} | Source: {hit['source']} | Distance: {hit['distance']}\n")
        print(f"{hit['text']}\n")