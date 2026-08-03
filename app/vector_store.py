import chromadb
from sentence_transformers import SentenceTransformer


class VectorStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(path="chroma_db")

        self.collection = self.client.get_or_create_collection(
            name="student_handbook"
        )

        self.model = SentenceTransformer("paraphrase-MiniLM-L3-v2")

    def add_chunks(self, chunks):
        if self.collection.count() > 0:
            print("Embeddings already exist.")
            return

        ids = []
        documents = []
        embeddings = []
        metadatas = []

        for i, chunk in enumerate(chunks):
            ids.append(str(i))
            documents.append(chunk["text"])
            embeddings.append(
                self.model.encode(chunk["text"]).tolist()
            )
            metadatas.append(
                {
                    "page": chunk["page"]
                }
            )

        self.collection.add(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

        print(f"{len(chunks)} chunks stored successfully.")

    def search(self, question, top_k=3):
        embedding = self.model.encode(question).tolist()

        return self.collection.query(
            query_embeddings=[embedding],
            n_results=top_k
        )