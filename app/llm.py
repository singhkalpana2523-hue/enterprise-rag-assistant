from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()  # Loads .env file

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_answer(context, query):

    prompt = f"""
You are an enterprise AI assistant.
Answer ONLY using the provided context.
If the answer is not in the context, say:
"The information is not available in the provided documents."

Context:
{context}

Question:
{query}

Answer:
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a helpful enterprise assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=300
    )

    return response.choices[0].message.content