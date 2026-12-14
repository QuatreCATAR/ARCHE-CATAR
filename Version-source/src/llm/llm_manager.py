from src.llm.prompt_builder import PromptBuilder


class LLMManager:

    def __init__(self, llm_client):

        self.llm_client = llm_client
        self.prompt_builder = PromptBuilder()

    def generate(self, question, contexte):

        print("\n===== CONTEXTE ENVOYÉ =====\n")
        print(contexte)
        print("\n===========================\n")

        prompt = self.prompt_builder.build(
            question,
            contexte
        )

        response = self.llm_client.generate(
            prompt
        )

        return response