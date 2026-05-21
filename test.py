from retriever import retrieve_chunks
from generator import generate_response

query = "types of rag"

retrieved_chunks = retrieve_chunks(query)

response = generate_response(
    query,
    retrieved_chunks
)

print(response)