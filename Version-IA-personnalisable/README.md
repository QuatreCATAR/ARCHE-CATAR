# ARCHE-CATAR
## Version IA personnalisable

### Présentation

ARCHE-CATAR est une interface documentaire permettant d'interroger le Corpus CATAR à l'aide d'une intelligence artificielle.

Le logiciel repose sur une architecture de recherche documentaire augmentée (RAG) permettant à l'intelligence artificielle de construire ses réponses à partir du contenu du corpus plutôt qu'à partir de connaissances codées dans le programme.

La compréhension doit émerger du corpus.

---

## Philosophie du projet

Le principe fondamental d'ARCHE-CATAR est simple :

**La connaissance appartient au Corpus CATAR.**

Le logiciel ne contient pas les relations intellectuelles du système.

Le programme recherche les passages pertinents, construit un contexte documentaire puis transmet ce contexte à l'intelligence artificielle qui réalise la synthèse.

Architecture générale :

```text
Question utilisateur
        ↓
Recherche documentaire
        ↓
Passages pertinents
        ↓
Contexte documentaire
        ↓
LLM
        ↓
Réponse
```

---

## Fonctionnalités

- Consultation du Corpus CATAR
- Recherche documentaire augmentée (RAG)
- Recherche vectorielle
- Reranking documentaire par CrossEncoder
- Utilisation de modèles IA via Ollama
- Sélection du modèle IA
- Configuration de l'assistance IA
- Fonction Oracle « ET IN ARCADIA EGO »
- Architecture documentaire extensible

---

## Public concerné

Cette version est destinée aux utilisateurs souhaitant :

- sélectionner leur propre modèle IA ;
- comparer plusieurs modèles Ollama ;
- expérimenter différentes approches de raisonnement ;
- maintenir ou faire évoluer leur installation ;
- personnaliser leur environnement documentaire.

---

## Prérequis

### Windows

- Python
- Ollama

### Ubuntu

- Python
- Ollama

---

## Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/VOTRE_DEPOT/CORPUS-CATAR.git
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 3. Installer au moins un modèle Ollama

Exemple :

```bash
ollama pull qwen2.5:7b
```

D'autres modèles compatibles peuvent être utilisés.

---

## Reconstruction de l'index documentaire

Après toute modification du corpus :

```bash
python build_rag_index.py
```

---

## Lancement

```bash
python run.py
```

---

## Structure documentaire

Sources actives :

```text
corpus/thematic
corpus/llm
```

Source spécialisée :

```text
corpus/originals/oracle_minou.txt
```

Source historique archivée :

```text
corpus/originals/CorpusCATAR.parquet
```

---

## Architecture documentaire

Voir le document :

```text
ARCHITECTURE_RAG.md
```

---

## Version validée

Cette version repose sur :

```text
rag_engine.py
build_rag_index.py
rag_index.json
rag_retriever_v2.py
```

La connaissance provient exclusivement du Corpus CATAR.

Les relations intellectuelles ne sont pas codées dans le logiciel mais construites à partir du contexte documentaire transmis à l'intelligence artificielle.

---

## Licence

Apache License
Version 2.0, January 2004
http://www.apache.org/licenses/

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

1. Definitions.

"License" shall mean the terms and conditions for use, reproduction,
and distribution as defined by Sections 1 through 9 of this document.

"Licensor" shall mean the copyright owner or entity authorized by
the copyright owner that is granting the License.

"Legal Entity" shall mean the union of the acting entity and all
other entities that control, are controlled by, or are under common
control with that entity.

"You" (or "Your") shall mean an individual or Legal Entity
exercising permissions granted by this License.

"Source" form shall mean the preferred form for making modifications.

"Object" form shall mean any form resulting from mechanical
transformation or translation of a Source form.

"Work" shall mean the work of authorship made available under the
License.

"Derivative Works" shall mean any work based on the Work.

"Contribution" shall mean any work intentionally submitted to the
Licensor for inclusion in the Work.

"Contributor" shall mean Licensor and any individual or Legal Entity
on behalf of whom a Contribution has been received.

2. Grant of Copyright License.

Subject to the terms and conditions of this License, each Contributor
grants You a perpetual, worldwide, non-exclusive, no-charge,
royalty-free, irrevocable copyright license to reproduce, prepare
Derivative Works of, publicly display, publicly perform, sublicense,
and distribute the Work and such Derivative Works.

3. Grant of Patent License.

Subject to the terms and conditions of this License, each Contributor
grants You a perpetual, worldwide, non-exclusive, no-charge,
royalty-free, irrevocable patent license to make, have made, use,
offer to sell, sell, import, and otherwise transfer the Work.

4. Redistribution.

You may reproduce and distribute copies of the Work or Derivative
Works thereof in any medium, with or without modifications, and in
Source or Object form, provided that You meet the following
conditions:

(a) You must give any other recipients of the Work or Derivative
Works a copy of this License; and

(b) You must cause any modified files to carry prominent notices
stating that You changed the files; and

(c) You must retain, in the Source form of any Derivative Works,
all copyright, patent, trademark, and attribution notices from
the Source form of the Work; and

(d) If the Work includes a "NOTICE" text file, any Derivative
Works must include a readable copy of the attribution notices.

5. Submission of Contributions.

Unless You explicitly state otherwise, any Contribution submitted
for inclusion in the Work shall be under the terms of this License.

6. Trademarks.

This License does not grant permission to use the trade names,
trademarks, service marks, or product names of the Licensor.

7. Disclaimer of Warranty.

Unless required by applicable law or agreed to in writing,
Licensor provides the Work on an "AS IS" BASIS, WITHOUT WARRANTIES
OR CONDITIONS OF ANY KIND.

8. Limitation of Liability.

In no event and under no legal theory shall any Contributor be
liable for damages arising out of the use of the Work.

9. Accepting Warranty or Additional Liability.

While redistributing the Work, You may choose to offer support,
warranty, indemnity, or other liability obligations only on Your
own behalf.

END OF TERMS AND CONDITIONS

Licence
ARCHE-CATAR est distribué sous licence Apache License 2.0.

Voir le fichier LICENSE pour le texte complet de la licence.
