import os
from dotenv import load_dotenv
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_google_genai import ChatGoogleGenerativeAI 

load_dotenv()


def get_llm(model: str) -> BaseChatModel:
    project = os.getenv("GOOGLE_CLOUD_PROJECT")
    location = os.getenv("GOOGLE_CLOUD_LOCATION")
    supported_model={"gemini-2.5-flash-lite": "gemini-2.5-flash-lite",
        "gemini-flash-lite": "gemini-2.5-flash-lite"}
    if model in supported_model:
        llm = ChatGoogleGenerativeAI(
            model=supported_model[model],
            temperature=0,
            project=project,
            location=location
        )
        return llm