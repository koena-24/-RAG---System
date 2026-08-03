from app.vector_store import VectorStore

vector_store = VectorStore()

question = input("Ask a question: ")

results = vector_store.search(question)

print("\nTop Results:\n")

for i, document in enumerate(results["documents"][0]):
    print(f"Result {i + 1}")
    print("-" * 50)
    print(document)
    print()
    print("Source:", results["metadatas"][0][i])
    print("\n")