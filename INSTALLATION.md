# ARCHE-CATAR
## Guide d'installation

### Présentation

Ce document décrit la procédure d'installation de la version de référence actuellement validée d'ARCHE-CATAR.

Cette version repose sur :

- Python
- Ollama
- Qwen 2.5 7B
- PyQt5
- Architecture documentaire RAG validée

---

# Configuration IA de référence

La configuration utilisée pour la validation officielle de cette version est :

```json
{
    "use_llm": true,
    "model": "qwen2.5:7b"
}
```

Cette configuration constitue la référence actuelle du projet.

---

# Recommandation concernant le modèle IA

Le modèle :

```text
qwen2.5:7b
```

a été retenu comme configuration de référence car il a permis de valider avec succès l'ensemble des fonctionnalités documentaires d'ARCHE-CATAR.

Cette configuration offre un équilibre satisfaisant entre :

- qualité des réponses ;
- cohérence documentaire ;
- stabilité générale ;
- compatibilité avec une large gamme d'ordinateurs.

---

# Évolution possible

Les utilisateurs disposant d'un matériel plus puissant peuvent expérimenter des modèles plus avancés compatibles avec Ollama.

La qualité des réponses peut varier en fonction :

- du modèle utilisé ;
- de la quantité de mémoire disponible ;
- de la puissance du processeur ;
- des ressources générales de la machine.

ARCHE-CATAR reste ouvert à l'évolution future des modèles pris en charge par Ollama.

La validation du projet a cependant été réalisée avec :

```text
qwen2.5:7b
```

qui demeure la configuration de référence.

---

# Installation sous Windows

## 1. Installer Python

Télécharger et installer Python :

https://www.python.org/downloads/

Vérifier l'installation :

```bash
python --version
```

---

## 2. Installer Ollama

Télécharger et installer Ollama :

https://ollama.com

Vérifier l'installation :

```bash
ollama --version
```

---

## 3. Installer le modèle IA de référence

```bash
ollama pull qwen2.5:7b
```

---

## 4. Installer les dépendances Python

Depuis le dossier Version-source :

```bash
pip install -r requirements.txt
```

---

## 5. Lancer ARCHE-CATAR

```bash
python run.py
```

---

# Installation sous Ubuntu

## 1. Installer Python

```bash
sudo apt update
sudo apt install python3 python3-pip
```

Vérification :

```bash
python3 --version
```

---

## 2. Installer Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Vérification :

```bash
ollama --version
```

---

## 3. Installer le modèle IA de référence

```bash
ollama pull qwen2.5:7b
```

---

## 4. Installer les dépendances Python

Depuis le dossier Version-source :

```bash
pip3 install -r requirements.txt
```

---

## 5. Lancer ARCHE-CATAR

```bash
python3 run.py
```

---

# Reconstruction de l'index documentaire

La reconstruction de l'index n'est nécessaire qu'après modification du Corpus CATAR.

Commande :

```bash
python build_rag_index.py
```

---

# Validation de l'installation

Une installation correcte permet notamment d'obtenir des réponses documentaires cohérentes aux questions suivantes :

```text
Qu'est-ce que Soije ?
```

```text
Explique moi l'équation Pi - h = Phi.
```

```text
Qui est Apophis ?
```

---

# Architecture documentaire

Le principe fondamental d'ARCHE-CATAR est :

```text
La connaissance appartient au Corpus CATAR.
```

Le logiciel ne contient pas les relations intellectuelles du système.

Le moteur documentaire recherche les passages pertinents puis transmet le contexte résultant à l'intelligence artificielle qui réalise la synthèse.

```text
Question utilisateur
        ↓
Recherche documentaire
        ↓
Passages pertinents
        ↓
Contexte documentaire
        ↓
IA
        ↓
Réponse
```

---

# Documentation complémentaire

Consulter également :

```text
README.md
ARCHITECTURE_RAG.md
VERSION ACTUELLE VALIDE.md
```

pour une description complète du fonctionnement et de l'architecture du projet.
