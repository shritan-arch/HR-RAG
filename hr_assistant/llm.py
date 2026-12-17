"step 6: connect to the llm"

from langchain_groq import ChatGroq

from hr_assistant import config

def get_llm():
    """return the groq chat model. reads GROQ_API_KEY from the environement"""
    return ChatGroq(model = config.LLM_MODEL_NAME, temperature = 0)



