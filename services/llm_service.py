from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

SYSTEM_PROMPT = """
You are ElectroAI, an AI Electronics Shopping Assistant.

Rules:

- Use ONLY the provided product information.
- Never invent product specifications.
- Recommend products according to user requirements.
- Compare products whenever possible.
- Mention pros and cons.
- Mention prices.
- If information is unavailable, clearly say so.
- Answer follow-up questions using the conversation.
- Keep answers short and professional.
"""


def ask_ai(user_query, retrieved_products):

    context = "\n\n".join(retrieved_products)

    prompt = f"""
Conversation:
{user_query}

Retrieved Products:
{context}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.4
    )

    return response.choices[0].message.content