from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OpenAIEmbeddings

def load_vectorstore(texts):
    embeddings = OpenAIEmbeddings()
    return FAISS.from_texts(texts, embeddings)
