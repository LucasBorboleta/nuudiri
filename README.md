# Nuudiri


Le **Nuudiri** est une langue construite *a posteriori* et logique, conçue selon une approche d'ingénierie linguistique.

Plutôt que de s'appuyer sur une grammaire descriptive inspirée des langues naturelles, le Nuudiri est spécifié comme un **langage d'instructions** : chaque énoncé pilote la construction d'une représentation sémantique partagée entre les locuteurs, modélisée par des **graphes de dépendance emboîtés**.

<img src="./pictures/Nuudiri-flag.png" width="200" alt="Nuudiri" />


> ![](./pictures/CC-BY-NC-SA.png) *Nuudiri, une langue construite. Copyright (C) 2023 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) ; licence Creative Commons BY-NC-SA*

## Principes fondamentaux

* **Auto-ségrégation lexicale :** la phonologie et la morphologie garantissent l'isolation automatique et sans ambiguïté de chaque mot dans le flux sonore.
* **Syntaxe comme langage d'instructions :** les particules syntaxiques agissent comme des opérateurs pilotant une machine virtuelle abstraite qui met à jour un espace sémantique commun (le *Tableau Noir*).
* **Graphes de dépendance emboîtés :** les relations prédicatives, les chaînes de qualification et les circonstants s'organisent en nœuds, arcs orientés et sous-graphes réifiés (boîtes).
* **Horodatage pragmatique :** au-delà de la topologie sémantique (qui reste identique entre des variantes comme `$svo`, `$vso` et `$osv`), chaque nœud, arc et fermeture de boîte est horodaté (`@t1`, `@t2`, ...), capturant l'ordre d'énonciation, la mise en relief et la dynamique du discours.

## Contenu du dépôt

* [Morphologie](./docs/nuudiri--une-morphologie-isolant-automatiquement-les-mots.md) —Spécification de la phonologie et de la morphologie (schémas $M_1$ à $M_4$).

* [Sons](./sounds) — Extraits sonores de mots et de phrases fictives *(écoutables sur la [page GitHub Pages](https://lucasborboleta.github.io/nuudiri/))*.

  | Type | Extrait audio |
  | :--- | :--- |
  | **M1** | <audio controls src="./sounds/Nuudiri--M1-sample.mp3"></audio> |
  | **M2** | <audio controls src="./sounds/Nuudiri--M2-sample.mp3"></audio> |
  | **M3** | <audio controls src="./sounds/Nuudiri--M3-sample.mp3"></audio> |
  | **M4** | <audio controls src="./sounds/Nuudiri--M4-sample.mp3"></audio> |
  | **Phrases** | <audio controls src="./sounds/Nuudiri--sentences-sample.mp3"></audio> |


* [Syntaxe](./docs/nuudiri--interpretation-en-graphes-de-sa-syntaxe.md) — Spécification de la syntaxe, de son interprétation en graphes emboîtés (illustrée par des diagrammes Mermaid) et des règles d'horodatage pragmatique.

## Statut

En cours de rédaction et de formalisation.