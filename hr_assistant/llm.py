"step 6: connect to the llm"

from langchain_groq import ChatGroq

from hr_assistant import config
from hr_assistant.logger import get_logger

logger = get_logger(__name__)

def get_llm():
    """return the groq chat model. reads GROQ_API_KEY from the environement"""
    logger.info("Initializing LLM '%s'", config.LLM_MODEL_NAME)
    return ChatGroq(model = config.LLM_MODEL_NAME, temperature = 0)




