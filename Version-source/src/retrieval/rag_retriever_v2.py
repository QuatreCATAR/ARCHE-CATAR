import subprocess


class RagRetriever:

    def __init__(self):

        print(
            "✅ RagRetriever V2 actif"
        )

    def query(
        self,
        question
    ):

        try:

            result = subprocess.run(
                [
                    "python",
                    "rag_engine.py",
                    question
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace"
            )

            print("\n===== STDOUT =====\n")
            print(result.stdout)

            print("\n===== STDERR =====\n")
            print(result.stderr)

            return result.stdout.strip()

        except Exception as e:

            return (
                "Erreur moteur RAG : "
                + str(e)
            )