import chromadb

from dotenv import load_dotenv

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from sentence_transformers import (
    SentenceTransformer
)

load_dotenv()

from src.config import (
    DB_DIR,
    TOP_K
)


class LocalRAGPipeline:

    def __init__(self):

        # Local Embedding Model
        self.embedding_model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        # Chroma Database
        self.chroma_client = chromadb.PersistentClient(
            path=DB_DIR
        )

        self.collection = (
            self.chroma_client.get_or_create_collection(
                name="support_kb"
            )
        )

    # ---------------------------------------
    # Embedding
    # ---------------------------------------

    def get_embedding(
        self,
        text: str
    ):

        embedding = self.embedding_model.encode(
            text
        )

        return embedding.tolist()

    # ---------------------------------------
    # Ingestion
    # ---------------------------------------

    def ingest_document(
        self,
        doc_name: str,
        content: str
    ):

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

        chunks = splitter.split_text(
            content
        )

        for idx, chunk in enumerate(chunks):

            embedding = self.get_embedding(
                chunk
            )

            chunk_id = (
                f"{doc_name}_{idx}"
            )

            self.collection.add(
                ids=[chunk_id],
                embeddings=[embedding],
                documents=[chunk],
                metadatas=[
                    {
                        "source": doc_name,
                        "chunk": idx
                    }
                ]
            )

    # ---------------------------------------
    # Retrieval
    # ---------------------------------------

    def retrieve_context(
        self,
        query,
        top_k=TOP_K
    ):

        query_embedding = self.get_embedding(
            query
        )

        results = self.collection.query(
            query_embeddings=[
                query_embedding
            ],
            n_results=top_k
        )

        retrieved_items = []

        try:

            docs = results["documents"][0]

            metadata = results["metadatas"][0]

            distances = results["distances"][0]

            for i in range(len(docs)):

                similarity = max(
                    0.0,
                    1 - float(distances[i])
                )

                retrieved_items.append(
                    {
                        "text": docs[i],
                        "source": metadata[i]["source"],
                        "score": similarity
                    }
                )

        except Exception as e:

            print(
                "Retrieval Error:",
                e
            )

        return retrieved_items


# ---------------------------------------
# Wrapper
# ---------------------------------------

rag = LocalRAGPipeline()


def retrieve(query):

    return rag.retrieve_context(
        query,
        top_k=TOP_K
    )