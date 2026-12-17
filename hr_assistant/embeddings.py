"""step 3: turn text into numbers (vectors) using Jina."""

from langchain_community.embeddings import JinaEmbeddings

from hr_assistant import config

def get_embeddings_model():
    """return a Jina embeddings model. reads JINA_API_KEY from the environement. 
    environement variables are already loaded in the config file, and after this model name will be also fetched"""

    return JinaEmbeddings(model_name=config.EMBEDDING_MODEL_NAME)








