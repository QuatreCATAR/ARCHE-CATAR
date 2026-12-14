import json
import sys

sys.stdout.reconfigure(
    encoding="utf-8"
)

import numpy as np

from sentence_transformers import (
    SentenceTransformer,
    CrossEncoder
)

with open(
    "rag_index.json",
    "r",
    encoding="utf-8"
) as f:

    chunks = json.load(f)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)

question = " ".join(
    sys.argv[1:]
)

if not question:

    print(
        "Aucune question fournie."
    )

    sys.exit()

# ====================================
# EMBEDDING QUESTION
# ====================================

question_embedding = np.array(
    model.encode(question)
)

# ====================================
# SIMILARITÉ COSINUS
# ====================================

scores = []

for chunk in chunks:

    embedding = np.array(
        chunk["embedding"]
    )

    score = np.dot(
        question_embedding,
        embedding
    ) / (
        np.linalg.norm(
            question_embedding
        )
        *
        np.linalg.norm(
            embedding
        )
    )

    scores.append(
        (
            score,
            chunk
        )
    )

scores.sort(
    reverse=True,
    key=lambda x: x[0]
)

top20 = [
    chunk
    for score, chunk
    in scores[:20]
]

# ====================================
# CROSS ENCODER
# ====================================

if not top20:

    print(
        "Aucun contexte trouvé."
    )

    sys.exit()

paires = [
    [
        question,
        chunk["content"]
    ]
    for chunk in top20
]

rerank_scores = (
    reranker.predict(
        paires
    )
)

classement = list(
    zip(
        rerank_scores,
        top20
    )
)

classement.sort(
    reverse=True,
    key=lambda x: x[0]
)

# ====================================
# CONTEXTE
# ====================================

contexte = ""

for score, chunk in classement[:3]:

    contexte += (
        f"SOURCE : "
        f"{chunk['source']}\n\n"
    )

    contexte += (
        chunk["content"]
    )

    contexte += (
        "\n\n"
        "-------------------"
        "\n\n"
    )

print(contexte)