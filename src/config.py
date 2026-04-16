import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load keys from the .env file
load_dotenv()

def get_openrouter_llm(model_name="openrouter/free"):
    """
    Using openrouter/free automatically routes the request to 
    the best available free model that is currently online.
    """
    return ChatOpenAI(
        api_key=os.getenv("OPENROUTER_API_KEY"),
        base_url="https://openrouter.ai/api/v1",
        model=model_name,
        temperature=0, 
        default_headers={
            "HTTP-Referer": "https://github.com/yourusername/enterprise-agent", 
            "X-Title": "Enterprise Agent System" 
        }
    )

llm = get_openrouter_llm()