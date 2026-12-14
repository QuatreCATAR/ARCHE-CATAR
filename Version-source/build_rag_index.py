from pathlib import Path
import json

from sentence_transformers import (
    SentenceTransformer
)

print("Chargement du modèle...")

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

print("✅ Modèle chargé")

chunks = []

# =====================================================
# LE CARRÉ CATAR
# =====================================================

print("Lecture du Carré CATAR...")

with open(
    "corpus/llm/01-Le-Carre-CATAR-texte.md",
    "r",
    encoding="utf-8"
) as f:

    contenu = f.read()

for chapitre in contenu.split("\n# "):

    chapitre = chapitre.strip()

    if not chapitre:
        continue

    paragraphes = [
        p.strip()
        for p in chapitre.split("\n\n")
        if p.strip()
    ]

    paragraphes_valides = [
        p
        for p in paragraphes
        if len(p) >= 100
    ]

    for i in range(
        len(paragraphes_valides) - 1
    ):

        chunk = (
            paragraphes_valides[i]
            + "\n\n"
            + paragraphes_valides[i + 1]
        )

        chunks.append(
            {
                "source": "Carré CATAR",
                "content": chunk
            }
        )

# =====================================================
# LE DIVIN PAR MINOU
# =====================================================

print("Lecture du Divin par MINOU...")

with open(
    "corpus/llm/02-Le-Divin-par-MINOU.md",
    "r",
    encoding="utf-8"
) as f:

    contenu = f.read()

lignes = contenu.splitlines()

blocs = []
courant = []

for ligne in lignes:

    ligne = ligne.strip()

    if (
        ligne.startswith("Michel:")
        or ligne.startswith("La chatte égyptienne:")
        or ligne.startswith("***Michel:")
        or ligne.startswith("***La chatte égyptienne:")
    ):

        if courant:

            blocs.append(
                "\n".join(courant)
            )

        courant = [ligne]

    else:

        courant.append(ligne)

if courant:

    blocs.append(
        "\n".join(courant)
    )

for i in range(
    0,
    len(blocs),
    6
):

    chunk = "\n\n".join(
        blocs[i:i + 6]
    ).strip()

    if len(chunk) < 100:
        continue

    chunks.append(
        {
            "source": "Divin par MINOU",
            "content": chunk
        }
    )

# =====================================================
# D.PHI TOTAL
# =====================================================

print("Lecture du D.Phi TOTAL...")

with open(
    "corpus/llm/03-D-Phi-TOTAL.md",
    "r",
    encoding="utf-8"
) as f:

    contenu = f.read()

sections = contenu.split(
    "## Catar a dit:"
)

for section in sections:

    section = section.strip()

    if len(section) < 100:
        continue

    chunks.append(
        {
            "source": "D.Phi TOTAL",
            "content": section
        }
    )

# =====================================================
# THEMATIC
# =====================================================

print("Lecture du corpus thematic...")

thematic_path = Path(
    "corpus/thematic"
)

for file in thematic_path.glob("*.md"):

    with open(
        file,
        "r",
        encoding="utf-8"
    ) as f:

        contenu = f.read()

    sections = [
        s.strip()
        for s in contenu.split("\n## ")
        if s.strip()
    ]

    for section in sections:

        if len(section) < 50:
            continue

        chunks.append(
            {
                "source":
                f"Thematic/{file.stem}",
                "content":
                section
            }
        )

print(
    f"{len(chunks)} chunks trouvés."
)

# =====================================================
# EMBEDDINGS
# =====================================================

print(
    "Calcul des embeddings..."
)

for i, chunk in enumerate(chunks):

    chunk["embedding"] = (
        model.encode(
            chunk["content"]
        ).tolist()
    )

    if (i + 1) % 50 == 0:

        print(
            f"{i+1}/{len(chunks)}"
        )

# =====================================================
# SAUVEGARDE
# =====================================================

with open(
    "rag_index.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        chunks,
        f,
        ensure_ascii=False
    )

print(
    "\n✅ Index sauvegardé : rag_index.json"
)