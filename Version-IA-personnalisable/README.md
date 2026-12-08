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

Le projet CORPUS-CATAR repose sur une distinction entre le logiciel ARCHE-CATAR et le Corpus CATAR.

### Logiciel ARCHE-CATAR

Le code source du logiciel ARCHE-CATAR est distribué sous licence :

**Apache License 2.0**

Cette licence autorise notamment :

- l'utilisation ;
- l'étude ;
- la modification ;
- la redistribution ;
- l'intégration dans d'autres projets ;

dans les conditions prévues par la licence Apache 2.0.

---

### Corpus CATAR

Le Corpus CATAR est distribué sous licence :

**Creative Commons Attribution - Pas de modification 4.0 International (CC BY-ND 4.0)**

Cette licence autorise :

- la consultation ;
- le partage ;
- la diffusion ;
- la citation ;

à condition de mentionner l'auteur.

En revanche, cette licence n'autorise pas :

- la modification du corpus ;
- l'adaptation du corpus ;
- la publication de versions modifiées du corpus ;
- la création d'œuvres dérivées à partir du corpus.

Le Corpus CATAR doit être conservé dans son intégrité documentaire.

---

### Principe général

Le logiciel ARCHE-CATAR est libre d'évoluer.

Le Corpus CATAR constitue la référence documentaire originale utilisée par le logiciel et demeure soumis à sa propre licence de diffusion.

Cette séparation permet :

- l'amélioration du logiciel ;
- la contribution technique au projet ;
- la protection du contenu du Corpus CATAR.

Voir le fichier LICENSE pour le texte complet de la licence.
