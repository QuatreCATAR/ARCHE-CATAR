# ARCHE-CATAR
## Version source

### Présentation

Ce dossier contient la version source de référence du projet ARCHE-CATAR.

La Version source constitue la base commune utilisée pour produire les différentes déclinaisons du logiciel.

Elle regroupe l'ensemble des éléments nécessaires au fonctionnement du moteur documentaire :

- corpus CATAR ;
- moteur RAG ;
- index vectoriel ;
- interface utilisateur ;
- configuration IA ;
- outils de maintenance.

---

## Rôle de la Version source

La Version source n'est pas destinée à être distribuée directement aux utilisateurs finaux.

Elle constitue la référence technique à partir de laquelle sont construites les versions destinées à la diffusion.

---

## Versions dérivées

À partir de cette Version source sont produites :

### Version IA personnalisable

Destinée aux utilisateurs souhaitant :

- choisir leur modèle IA ;
- configurer leur environnement ;
- expérimenter différentes approches documentaires ;
- maintenir leur installation.

---

### Version IA minimale fonctionnelle

Destinée aux utilisateurs souhaitant :

- une installation simplifiée ;
- une configuration prédéfinie ;
- un accès immédiat au Corpus CATAR.

Cette version est actuellement en cours de préparation.

---

## Principe fondamental

La connaissance appartient au Corpus CATAR.

Les relations intellectuelles ne sont pas codées dans le logiciel.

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

## Architecture

La description détaillée de l'architecture documentaire est disponible dans :

```text
ARCHITECTURE_RAG.md
```

---

## Statut

Cette version constitue la référence technique du projet ARCHE-CATAR.

Les versions distribuées doivent être dérivées de cette base afin de garantir la cohérence du moteur documentaire et du Corpus CATAR.
