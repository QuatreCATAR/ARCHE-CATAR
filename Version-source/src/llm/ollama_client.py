import subprocess
import time

from src.llm.llm_interface import LLMInterface


class OllamaClient(LLMInterface):

    def __init__(self, model="qwen2.5:7b"):
        self.model = model

    def generate(self, prompt):

        try:

            print(
                f"\nModèle utilisé : {self.model}"
            )

            print(
                f"Longueur prompt : "
                f"{len(prompt)} caractères"
            )

            debut = time.time()

            result = subprocess.run(
                ["ollama", "run", self.model],
                input=prompt,
                text=True,
                capture_output=True,
                encoding="utf-8",
                errors="replace"
            )

            duree = time.time() - debut

            print(
                f"Temps Ollama : "
                f"{duree:.1f} s"
            )

            return result.stdout.strip()

        except FileNotFoundError:

            return (
                "Ollama n'est pas installé "
                "ou n'est pas accessible sur ce système."
            )