from langchain_google_genai import ChatGoogleGenerativeAI
from config import GEMINI_API_KEY, LLM_MODEL

llm = ChatGoogleGenerativeAI(
    model=LLM_MODEL,
    google_api_key=GEMINI_API_KEY
)

def generate_answer(context, query):
    prompt = f"""
You are a helpful assistant.

Context:
{context}

Question:
{query}

Answer clearly and concisely.
"""

    return llm.invoke(prompt).content