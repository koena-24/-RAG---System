from app.vector_store import VectorStore


class HandbookAssistant:
    def __init__(self):
        self.vector_store = VectorStore()

    def ask(self, question):
        results = self.vector_store.search(question)

        document = results["documents"][0][0]
        page = results["metadatas"][0][0]["page"]

        return {
            "answer": document,
            "source": f"Page {page}"
        }