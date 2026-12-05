# Nuudiri


Le **Nuudiri** est une langue construite *a posteriori* et logique, conçue selon une approche d'ingénierie linguistique.

Bien qu'à terme le Nuudiri vise à être parlé et appris comme une langue naturelle, la mise au point de sa grammaire s'appuie sur un **langage d'instructions** : chaque énoncé pilote la construction d'une représentation sémantique modélisée par des **graphes de dépendance emboîtés**, partagée entre les locuteurs.

<p align="center">
  <img src="./pictures/nuudiri-flag.png" width="250" alt="Nuudiri" />
</p>
<p align="center">
  <img src="./pictures/parler-droite.jpeg" width="200" alt="parler" /><img src="./pictures/parler-gauche.jpeg" width="200" alt="parler" />
</p>

> ![](./pictures/CC-BY-NC-SA.png) *Nuudiri, une langue construite. Copyright (C) 2023 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) ; licence Creative Commons BY-NC-SA*

## Principes fondamentaux

* **Auto-ségrégation lexicale :** la phonologie et la morphologie garantissent l'isolation automatique et sans ambiguïté de chaque mot dans le flux sonore.
* **Syntaxe comme langage d'instructions :** les particules syntaxiques agissent comme des opérateurs pilotant une machine virtuelle abstraite qui met à jour un espace sémantique commun (le *Tableau Noir*).
* **Graphes de dépendance emboîtés :** les relations prédicatives, les chaînes de qualification et les circonstants s'organisent en nœuds, arcs orientés et sous-graphes réifiés (boîtes).
* **Horodatage pragmatique :** au-delà de la topologie sémantique (qui reste identique entre des variantes comme `$svo`, `$vso` et `$osv`), chaque nœud, arc et fermeture de boîte est horodaté (`@t1`, `@t2`, ...), capturant l'ordre d'énonciation, la mise en relief et la dynamique du discours.

> **Énoncé cible :** « Un petit homme porte un très grand chapeau vert clair. »

```mermaid
flowchart TD
    subgraph g1 [g1 Prédication qualifiée]
        n1(n1 porter) -->|sujet| n2(n2 homme)
        n1 -->|objet| n3(n3 chapeau)

        q1[q1 petit] -.->|qual| n2
        q2[q2 grand] -.->|qual| n3
        q3[q3 très] -.->|qual| q2
        q4[q4 vert] -.->|qual| n3
        q5[q5 clair] -.->|qual| q4
    end
```

## Contenu du dépôt

* [Morphologie](./docs/nuudiri--une-morphologie-isolant-automatiquement-les-mots.md) —Spécification de la phonologie et de la morphologie (schémas $M_1$ à $M_4$).
* [Sons](./sounds) — Extraits sonores de mots et de phrases fictives

<audio controls src="./sounds/nuudiri-random-sentences.mp3"></audio>

* [Syntaxe](./docs/nuudiri--interpretation-en-graphes-de-la-syntaxe.md) — Spécification de la syntaxe, de son interprétation en graphes emboîtés (illustrée par des diagrammes Mermaid) et des règles d'horodatage pragmatique.

## Statut

En cours de rédaction et de formalisation.