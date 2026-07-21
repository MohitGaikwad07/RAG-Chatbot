from langchain_core.output_parsers import StrOutputParser

from prompts.rag_prompt import prompt
from models.llm import load_llm

# Load the LLM only once
llm = load_llm()

# Output parser
parser = StrOutputParser()


def get_chain():
    """
    Creates and returns the RAG chain.

    Flow:
    Prompt
        ↓
    LLM
        ↓
    Output Parser
    """

    chain = prompt | llm | parser

    return chain