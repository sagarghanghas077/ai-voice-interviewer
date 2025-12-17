import os
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

class RAGRetriever:
    def __init__(self, file_path: str, index_path="data/rag_index"):
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        if os.path.exists(index_path):
            self.vectorstore = FAISS.load_local(
                index_path,
                embeddings,
                allow_dangerous_deserialization=True
            )
        else:
            loader = TextLoader(file_path)
            docs = loader.load()
            texts = [doc.page_content for doc in docs]

            self.vectorstore = FAISS.from_texts(texts, embeddings)
            self.vectorstore.save_local(index_path)

    def get_context(self, query: str, k: int = 1) -> str:
        docs = self.vectorstore.similarity_search(query, k=k)
        return "\n".join([doc.page_content for doc in docs])


# -----------------------------
# Singleton Loader
# -----------------------------
_rag_instance = None

def get_rag():
    global _rag_instance
    if _rag_instance is None:
        _rag_instance = RAGRetriever(
            file_path="data/job_descriptions/data_scientist.txt"
        )
    return _rag_instance
