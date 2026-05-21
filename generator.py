import os
from dotenv import load_dotenv
from groq import Groq


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_response(query, retrieved_chunks):

    context = ""

    for chunk in retrieved_chunks:
        context += chunk.page_content + "\n\n"

    prompt = f"""
    You are an academic assistant.

    Answer the user's question ONLY using the provided context.

    If the answer is not present in the context, say:
    "I could not find the answer in the uploaded documents."

    Context:
    {context}

    Question:
    {query}
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content