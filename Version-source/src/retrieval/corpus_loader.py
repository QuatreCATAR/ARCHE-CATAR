from pathlib import Path


class CorpusLoader:

    def __init__(self, path):
        self.path = Path(path)

    def load_documents(self):

        documents = {}

        for file in self.path.glob("*.md"):

            with open(
                file,
                "r",
                encoding="utf-8"
            ) as f:

                documents[file.stem] = f.read()

        return documents