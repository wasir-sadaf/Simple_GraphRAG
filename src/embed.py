from langchain_google_genai import GoogleGenerativeAIEmbeddings
from config import EMBED_MODEL, GEMINI_API_KEY

embeddings = GoogleGenerativeAIEmbeddings(
    model=EMBED_MODEL,
    google_api_key=GEMINI_API_KEY
)

def embed_text(texts):
    return embeddings.embed_documents(texts)

def embed_query(text):
    return embeddings.embed_query(text)