from langchain_groq import ChatGroq
from config import GROQ_API_KEY


def load_llm():
    """
    Loads the Groq LLM.

    This model is used for:
    - General Chat
    - RAG Question Answering
    - Resume Analysis
    - Career Suggestions
    """

    llm = ChatGroq(
        groq_api_key=GROQ_API_KEY,
        model="llama-3.3-70b-versatile",
        temperature=0.3,
        max_tokens=1024,
    )

    return llm