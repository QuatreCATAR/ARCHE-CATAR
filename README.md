# ARCHE-CATAR
Logiciel interactif de conversation avec agent spécialisé sur la connaissance universelle issue du Corpus Catar.

![Couverture-LE-CARRE-CATAR](https://github.com/QuatreCATAR/Catar-modeles-schemas-images/blob/main/Catar-11-couverture-livres/Le%20carr%C3%A9%20catar.jpg)

## Présentation

ARCHE-CATAR est une interface documentaire permettant d'interroger le Corpus CATAR à l'aide d'une intelligence artificielle.

Le logiciel s'appuie sur une architecture de recherche documentaire augmentée (RAG) afin de construire ses réponses à partir des informations présentes dans le corpus plutôt qu'à partir de connaissances codées dans le programme.

Le principe fondamental du projet est simple :

**La connaissance appartient au Corpus CATAR.**

Le rôle du logiciel consiste à rechercher les passages documentaires pertinents, à construire un contexte de référence puis à transmettre ce contexte à l'intelligence artificielle qui réalise la synthèse.

---

## Fonctionnement général

```text
Question utilisateur
        ↓
Recherche documentaire
        ↓
Passages pertinents
        ↓
Contexte documentaire
        ↓
Intelligence artificielle
        ↓
Réponse
```

---

## Structure du dépôt

### Version-source

Version officielle de référence du projet.

Elle contient :

- le Corpus CATAR ;
- le moteur documentaire ;
- l'interface utilisateur ;
- les outils de maintenance ;
- l'architecture RAG validée.

Cette version constitue la base commune utilisée pour toutes les évolutions futures du projet.

---

## Philosophie

Le logiciel ne doit pas contenir les relations intellectuelles du système CATAR.

La compréhension doit émerger du corpus lui-même.

Les notions telles que :

- Soije ;
- Moije ;
- Arcadie ;
- Acrasie ;
- Jeu Ontologique ;
- Jeu Miroir ;

sont interprétées par l'intelligence artificielle à partir des documents du corpus et non à partir de règles codées dans le logiciel.

---

## Documentation

Documents disponibles :

- `Version-source/README.md`
- `Version-source/INSTALLATION.md`
- `Version-source/ARCHITECTURE_RAG.md`
- `Version-source/VERSION ACTUELLE VALIDE.md`

---

## Licence

Le projet distingue :

### Logiciel ARCHE-CATAR

Licence Apache 2.0.

### Corpus CATAR

Licence Creative Commons Attribution – Pas de modification 4.0 International (CC BY-ND 4.0).

Le logiciel peut évoluer librement.

Le Corpus CATAR demeure la référence documentaire originale utilisée par le moteur.

---

## État du projet

Version actuellement validée :

```text
ARCHE-CATAR V1
```

Architecture documentaire :

```text
RAG + CrossEncoder + Ollama
```

Statut :

```text
Fonctionnel
Documenté
Maintenable
```
