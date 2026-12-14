import subprocess


class OllamaModels:

    @staticmethod
    def list_models():

        try:

            result = subprocess.run(
                ["ollama", "list"],
                capture_output=True,
                text=True
            )

            return result.stdout

        except Exception:

            return ""

    @staticmethod
    def count_models():

        output = OllamaModels.list_models()

        lines = output.strip().split("\n")

        if len(lines) <= 1:
            return 0

        return len(lines) - 1
        
    @staticmethod
    def model_exists(model_name):

        output = OllamaModels.list_models()

        return model_name in output
        
    @staticmethod
    def model_names():

        output = OllamaModels.list_models()

        lines = output.strip().split("\n")

        if len(lines) <= 1:
            return []

        names = []

        for line in lines[1:]:
            parts = line.split()

            if parts:
                names.append(parts[0])

        return names
