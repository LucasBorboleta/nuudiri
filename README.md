# Nuudiri

<div class="github-only">
  <blockquote>
    <strong>Lecture recommandée :</strong> pour profiter pleinement de la mise en page, des formules et des extraits audio, consultez la <a href="https://lucasborboleta.github.io/nuudiri/">version en ligne (GitHub Pages)</a>.
  </blockquote>
</div>

Le **Nuudiri** est une langue construite, conçue selon une approche d'ingénierie linguistique.

Bien qu'à terme le Nuudiri vise à être parlé et appris comme une langue naturelle, côté ingénierie, sa grammaire est conçue comme un **langage d'instructions** : chaque énoncé pilote la construction de **graphes de dépendance emboîtés** formant une représentation symbolique partagée entre les locuteurs. Cette formalisation vise à s'assurer de la non-ambiguïté des relations grammaticales. Par ailleurs, le Nuudiri conserve la richesse et les ambiguïtés sémantiques d'une langue vivante.

<p align="center">
  <img src="./pictures/nuudiri-flag.png" width="250" alt="Nuudiri" />
</p>
<p align="center">
  <img src="./pictures/parler-droite.jpeg" width="200" alt="parler" /><img src="./pictures/parler-gauche.jpeg" width="200" alt="parler" />
</p>

> ![](./pictures/CC-BY-NC-SA.png) *Nuudiri, une langue construite. Copyright (C) 2015-2026 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) ; licence Creative Commons BY-NC-SA*

## Principes fondamentaux

* **Auto-ségrégation lexicale :** la phonologie et la morphologie garantissent l'isolation automatique et sans ambiguïté de chaque mot dans le flux sonore.
* **Syntaxe comme langage d'instructions :** les particules syntaxiques agissent comme des opérateurs pilotant une machine virtuelle abstraite qui met à jour un espace sémantique commun (le *Tableau Noir*).
* **Graphes de dépendance emboîtés :** les relations prédicatives, les chaînes de qualification et les circonstants s'organisent en nœuds, arcs orientés et sous-graphes réifiés (boîtes).
* **Horodatage pragmatique :** au-delà de la topologie sémantique (qui reste identique entre des variantes comme `$svo`, `$vso` et `$osv`), chaque nœud, arc et fermeture de boîte est horodaté (`@t1`, `@t2`, ...), capturant l'ordre d'énonciation, la mise en relief et la dynamique du discours.

> **Énoncé cible :** « Un petit homme porte un très grand chapeau vert clair. »
>
> **Syntaxe Nuudiri :** `$svo homme petit $a porter $a chapeau grand très $q vert clair $e`  *(notation symbolique)*

```mermaid
flowchart TD
    subgraph g1 [g1 Prédication qualifiée ; horodatage effacé]
        n1(n1 porter) -->|sujet| n2(n2 homme)
        n1 -->|objet| n3(n3 chapeau)

        q1[q1 petit] -.->|qual| n2
        q2[q2 grand] -.->|qual| n3
        q3[q3 très] -.->|qual| q2
        q4[q4 vert] -.->|qual| n3
        q5[q5 clair] -.->|qual| q4
    end
```

## Description détaillée

Le Nuudiri est décrit en plusieurs mémos thématiques, accompagnés d'extraits sonores :

* [Morphologie](./docs/nuudiri--une-morphologie-isolant-automatiquement-les-mots.md) — Spécification de la phonologie et de la morphologie (schémas $M_1$ à $M_4$).
* [Sons](./sounds/) — Extraits sonores de mots et de phrases fictives.
* [Formation du lexique](./docs/nuudiri--formation-du-lexique.md) — Allocation des racines, composition analytique, projections de rôles et noms propres.
* [Syntaxe](./docs/nuudiri--interpretation-en-graphes-de-la-syntaxe.md) — Spécification de la syntaxe, de son interprétation en graphes emboîtés (illustrée par des diagrammes Mermaid) et des règles d'horodatage pragmatique.

## Statut

En cours de rédaction et de formalisation.

## Inspirations et lectures

Le Nuudiri est un projet d'amateur, sans prétention universitaire. Mes lectures (et compréhensions certainement incomplètes !) des travaux académiques suivants ont directement inspiré ce projet, tout comme l'étude des deux langues construites, le Lojban et le Toki Pona, que je trouve fascinantes :

* **Lucien Tesnière**, *Éléments de syntaxe structurale* (1959) — pour la grammaire de dépendance, la notion de valence et la représentation structurale des énoncés.
* **Sylvain Kahane** — pour ses travaux sur la formalisation de la syntaxe de dépendance et sa traduction anglaise de référence de l'ouvrage de Tesnière (avec Timothy Osborne, *Elements of Structural Syntax*, 2015).
* **John F. Sowa**, *Conceptual Structures: Information Processing in Mind and Machine* (1984) — pour l'invention des graphes conceptuels (*Conceptual Graphs*) comme formalisme de représentation des connaissances.
* **Michel Chein et Marie-Laure Mugnier**, *Graph-based Knowledge Representation: Computational Foundations of Conceptual Graphs* (2009) — pour la formalisation mathématique et algorithmique des graphes conceptuels, en particulier les graphes emboîtés (*nested conceptual graphs*).
* **Le Lojban** (Logical Language Group) — pour sa morphologie auto-ségrégante, son approche logique de la prédication, ses compositions analogiques (*tanru*) et le principe de projection des arguments d'un prédicat.
* **Le Toki Pona** (Sonja Lang, 2001) — pour son minimalisme phonologique, sa typologie isolante et sa démonstration de la puissance expressive de la composition analytique à partir d'un lexique réduit.

## Motivations

* Le Nuudiri est avant tout un projet personnel, où le plaisir de construire et de cheminer compte autant pour moi que le résultat final.
* Concevoir une langue qui se parle sans effort particulier tout en la munissant d'une structure interne bien posée (l'interprétation en graphes), qui s'applique au-delà du périmètre d'une phrase avec ses subordonnées en visant globalement le discours.
* Ce projet ne vise ni l'universalité ni l'amélioration de la condition humaine — même si ce sont là de nobles intentions.

## Assistance IA

La conception linguistique du Nuudiri (phonologie, morphologie, syntaxe en graphes emboîtés et choix d'ingénierie) est entièrement humaine.

Ce projet s'appuie ponctuellement sur l'assistance de **Google Gemini** comme outil de travail pour :
* la rédaction et la mise en forme de la documentation (Markdown, Mermaid, Docsify / GitHub Pages) ;
* le développement de scripts utilitaires (notamment la génération audio par synthèse vocale) ;
* la création d'illustrations de présentation.