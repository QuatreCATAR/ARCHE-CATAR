ARCHE-CATAR - Architecture RAG cible
Principe général

La connaissance doit provenir du corpus.

Le code ne doit pas contenir les relations entre concepts.

Le rôle du moteur est :

Plain Text
QUESTION
↓
Recherche documentaire
↓
Chunks pertinents
↓
Contexte
↓
LLM
↓
Synthèse

Les relations intellectuelles doivent émerger du corpus et être réalisées par le LLM.

Sources actives

Sources utilisées par le moteur documentaire :

Plain Text
corpus/thematic
corpus/llm
Sources spécialisées

Ne participent pas au RAG principal.

Plain Text
corpus/originals/oracle_minou
 

Utilisation :

Plain Text
Fonction Oracle
ET IN ARCADIA EGO
Sources archivées
Plain Text
corpus/originals/CorpusCATAR.parquet

Contenu :

Plain Text
Ancienne représentation tabulaire
du corpus CATAR historique.

Statut :

Plain Text
Archive conservée
Non utilisée par le moteur RAG cible.
Préparation documentaire

Tous les documents actifs sont découpés en chunks.

Structure cible :

Python
{
"source": "...",
"titre": "...",
"contenu": "..."
}
Base documentaire

Tous les chunks sont réunis dans une base logique unique.

Aucune séparation fonctionnelle entre :

Plain Text
thematic
llm

Une seule connaissance documentaire.

Recherche

Question utilisateur :

Plain Text
Pourquoi l'absolu crée-t-il le relatif ?

↓

Recherche sur tous les chunks.

↓

Sélection des meilleurs résultats.

Par exemple :

Plain Text
Top 10
Top 15
Top 20

selon les essais futurs.

Construction du contexte

Le ContextBuilder assemble simplement les meilleurs chunks.

Aucune logique spécialisée :

Plain Text
Pas de ConceptExpander
 
Pas de concepts associés
 
Pas de règles codées à la main
 
Pas de navigation imposée
IA
Plain Text
Chunks pertinents
↓
PromptBuilder
↓
LLMManager
↓
Ollama
↓
Réponse
Rôle du LLM

Le LLM doit :

Plain Text
Définir
 
Relier
 
Comparer
 
Synthétiser

à partir exclusivement des chunks transmis.

Le LLM construit lui-même les relations entre :

Plain Text
Soije
 
Moije
 
Arcadie
 
Acrasie
 
Jeu Miroir
 
Jeu Ontologique
 
etc.
Ce qui est exclu

Le moteur ne doit pas contenir :

Plain Text
Graphes de concepts manuels
 
Listes de synonymes géantes
 
Relations codées à la main
 
Arbres de navigation spécialisés

La compréhension doit émerger du corpus.

Objectif

Construire un moteur documentaire simple, généralisable et maintenable.

La richesse conceptuelle de CATAR doit provenir :

Plain Text
du corpus

et non :

Plain Text
du code.

TYPE DE CHUNKING

1. Corpus thématique
   - découpage par sections ##

2. Ouvrages structurés
   - découpage par chapitres #

3. Documents dialogués
   - découpage par blocs de 3 échanges complets
     Michel / Chatte égyptienne