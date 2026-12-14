import shutil


class OllamaDetector:

    @staticmethod
    def is_installed():

        return shutil.which("ollama") is not None
