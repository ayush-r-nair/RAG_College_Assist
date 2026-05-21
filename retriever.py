from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def retrieve_chunks(query):

    vector_store = Chroma(
        persist_directory="chroma_db",
        embedding_function=embedding_model
    )

    results = vector_store.similarity_search(
        query,
        k=3
    )

    return results