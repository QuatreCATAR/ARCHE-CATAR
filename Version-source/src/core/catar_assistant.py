from src.retrieval.rag_retriever_v2 import RagRetriever

from src.llm.llm_manager import LLMManager
from src.llm.ollama_client import OllamaClient

from src.config.config_manager import ConfigManager


class CatarAssistant:

    def __init__(self):
    
        self.retriever = RagRetriever()

        config = ConfigManager.load()

        self.llm_manager = LLMManager(
            OllamaClient(
                model=config["model"]
            )
        )

    def answer(self, question):

        contexte = self.retriever.query(
            question
        )

        config = ConfigManager.load()

        if not config["use_llm"]:
            return contexte

        return self.llm_manager.generate(
            question,
            contexte
        )