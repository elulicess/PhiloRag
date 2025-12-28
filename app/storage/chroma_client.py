import chromadb # type: ignore
from chromadb.settings import Settings  # type: ignore
from typing import List, Dict, Any

class ChromaClient:
    def __init__(self, persist_path: str = "./chroma_db"):
        self.client = chromadb.PersistentClient(path=persist_path)
        self.collection = self.client.get_or_create_collection(
            name="philosophy_corpus",
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(
        self,
        documents: List[str],
        metadatas: List[Dict[str, Any]],
        ids: List[str]
    ):
        """
        Indexa fragmentos filosóficos con metadata académica obligatoria.
        """
        assert len(documents) == len(metadatas) == len(ids)

        self.collection.add(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )
