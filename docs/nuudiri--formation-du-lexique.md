# Nuudiri — Formation du lexique

*Allocation des racines, composition analytique, projections de rôles et noms propres*

> *Statut : Ébauche / document de travail*

---

## 1. Principes généraux

Le Nuudiri est une langue construite **isolante** dont la morphologie garantit l'auto-ségrégation des mots dans le flux sonore (voir *Nuudiri — Une morphologie isolant automatiquement les mots*).

Ce choix typologique impose deux contraintes directes sur la construction du vocabulaire :

1. **Invariabilité des mots :** aucune racine ne subit de flexion, de conjugaison ni de modification interne.
2. **Absence de soudure morphologique :** deux mots ne fusionnent jamais en un mot unique (pas d'affixes soudés comme dans les langues romanes, ni de formes abrégées de type *rafsi* / *lujvo* comme en Lojban).

Pour exprimer des concepts complexes, structurer des familles sémantiques et intégrer des noms propres sans alourdir la mémoire de règles de déformation, le Nuudiri combine **quatre mécanismes complémentaires** :

* l'allocation hiérarchisée des racines (`M1` à `M4`) ;
* la composition analytique et métaphorique (`$m`) ;
* la dérivation par projections de rôles sémantiques ;
* l'encapsulation des noms propres (`$id`).

> **Convention de notation :** dans ce document, les particules grammaticales qui ne sont pas encore affectées à une forme phonologique `M1` précise sont notées symboliquement avec un préfixe `$` (notamment `$m`, `$id`, les projecteurs de rôles et les éventuels marqueurs de fin de chaîne `$fin`).

---

## 2. Allocation des racines par classe morphologique

La morphologie fournit quatre classes de mots de capacités croissantes. Leur répartition suit un principe d'économie : plus un mot est fréquent ou fondamental, plus sa forme est courte.

| Classe | Capacité | Rôle dans le lexique |
| :--- | ---: | :--- |
| **$M1$** | 60 | Mots-outils : constructeurs de graphes, séparateurs, terminateurs, projecteurs de rôles, marqueurs circonstanciels. |
| **$M2$** | 1 728 | Vocabulaire primitif et concepts de base : briques élémentaires utilisées seules ou dans les compositions. |
| **$M3$** | 77 760 | Concepts complexes fréquents ou concrets méritant une racine indivisible pour éviter les périphrases longues. |
| **$M4$** | 2 073 600 | Vocabulaire spécialisé, scientifique, technique ou taxonomique. |

Le stock de **1 728 mots `M2`** est comparable au noyau de morphèmes courants du chinois mandarin (~1 500 à 2 000). Il suffit à couvrir l'essentiel des briques conceptuelles de base, tandis que les classes **`M3`** et **`M4`** offrent un raccourci lexical direct lorsque la concision prime sur la transparence étymologique.

---

## 3. Composition analytique et métaphorique (`$m`)

### 3.1. Principe

Pour forger un concept complexe à partir de mots existants sans les souder, le Nuudiri recourt à la **composition analytique** (à la manière du chinois ou du *tanru* en Lojban).

Syntaxiquement, un mot composé est introduit par un constructeur dédié **`$m`** (constructeur métaphorique ou analogique), qui ouvre une chaîne structurée sur le même modèle que les chaînes de qualification :

```text
$m  <terme_1>  <terme_2>  [... <terme_n>]  [$fin]
```

Contrairement à une qualification logique stricte (où la relation entre deux concepts est explicitée par le graphe syntaxique), une chaîne `$m` indique une **association sémantique ou analogique** dont le sens précis est fixé par le contexte ou figé par l'usage.

*Exemple symbolique (ordre déterminant / noyau à fixer avec la syntaxe) :*
* `$m ÉLECTRICITÉ CERVEAU` $\rightarrow$ *ordinateur*
* `$m FEU VÉHICULE` $\rightarrow$ *train*
* `$m CHIEN MAISON` $\rightarrow$ *niche*

### 3.2. Têtes sémantiques (quasi-affixes)

Une vingtaine de racines `M2` très générales (*personne, chose, lieu, outil/machine, action, état, étude/science, ensemble...*) peuvent jouer le rôle de **têtes sémantiques** dans une chaîne `$m`, reproduisant l'effet des suffixes productifs des langues flexionnelles :

* `$m SOIN PERSONNE` $\rightarrow$ *médecin*
* `$m SOIN LIEU` $\rightarrow$ *hôpital*
* `$m SOIN ÉTUDE` $\rightarrow$ *médecine*

### 3.3. Arbitrage entre composition `$m` et racine `M3`

Le lexique repose sur un « par cœur assisté » :

* **Par `$m` (transparence) :** les composés figés de `M2` ne demandent aucune règle morphologique et se mémorisent facilement une fois rencontrés, car leurs briques sont déjà connues.
* **Par `M3` (concision) :** lorsqu'un concept composé devient très fréquent dans l'usage (ou lorsque la métaphore devient trop lourde), on lui alloue directement une racine dédiée en `M3`.

---

## 4. Familles de mots par projections de rôles

### 4.1. Principe

Les langues flexionnelles dérivent des familles de mots autour d'une même racine en changeant sa terminaison (*vendre, vendeur, vente, vendable*). Pour offrir la même économie cognitive sans altérer la forme du mot, le Nuudiri traite les racines lexicales comme des **prédicats relationnels** et utilise des **opérateurs de projection** (`M1` placés en pré-position).

À la différence du Lojban — qui indexe les arguments par position numérique ($x_1, x_2, x_3\dots$) — le Nuudiri projette sur des **rôles sémantiques nommés** (agent, patient, bénéficiaire, instrument, lieu, événement, etc.), afin d'éviter d'avoir à mémoriser l'ordre arbitraire des arguments de chaque prédicat.

### 4.2. Exemple de dérivation régulière

Autour d'une unique racine invariante `VENDRE` :

| Notion | Construction symbolique | Interprétation |
| :--- | :--- | :--- |
| **vendre** | `VENDRE` | le prédicat / la relation elle-même |
| **vendeur** | `$agent VENDRE` | l'entité en rôle d'agent |
| **marchandise** | `$patient VENDRE` | l'entité en rôle d'objet vendu |
| **acheteur** | `$bénéficiaire VENDRE` | l'entité destinataire |
| **la vente** | `$événement VENDRE` | l'acte ou l'événement lui-même |
| **point de vente** | `$lieu VENDRE` | le lieu où se déroule l'action |

### 4.3. Distinction entre rôle ponctuel et catégorie permanente

La coexistence des projections et de la composition `$m` permet une nuance utile :

* **Par projection (`$agent VENDRE`) :** désigne *celui qui vend* dans la situation évoquée (rôle occasionnel, purement grammatical).
* **Par composition (`$m VENDRE PERSONNE` / `MÉTIER`) :** désigne un *vendeur de profession*, un commerçant (catégorie lexicale permanente).

---

## 5. Noms propres et noms étrangers (`$id`)

### 5.1. Structure de la chaîne `$id`

Un nom propre est introduit par un constructeur dédié **`$id`**, qui ouvre une chaîne de même structure que les chaînes de qualification ou les chaînes `$m` :

```text
$id  <bloc_1>  [<bloc_2> ...]  [$fin]
```

Ce mécanisme assure deux propriétés :
* **Absence d'ambiguïté lexicale :** tout mot placé sous `$id` est traité comme une étiquette identifiante et non comme un prédicat du lexique commun.
* **Support natif des noms composés :** les noms comportant plusieurs éléments (*Mont Saint-Michel*, *New York*) s'enchaînent naturellement sans soudure.

### 5.2. Règle stricte à l'oral : adaptation obligatoire

À l'oral, aucune séquence étrangère brute n'est admise : **tout nom étranger doit être rendu compatible avec la phonologie et la morphologie du Nuudiri** afin de préserver intégralement l'auto-ségrégation du flux sonore et la prononçabilité.

L'adaptation se fait en deux étapes :

1. **Adaptation phonologique :**
   * rabattement des consonnes étrangères vers les 12 consonnes du Nuudiri (`d, h, j, k, l, m, n, p, r, s, t, v`) ;
   * rabattement des voyelles vers `a, e, i, o, u` ;
   * ouverture systématique des syllabes en `CV` (insertion de voyelles d'épenthèse pour casser les groupes de consonnes ou les consonnes finales, et consonne d'appui devant une voyelle initiale).
2. **Mise en conformité morphologique (`M1`–`M4`) :** deux options restent à arbitrer lors de la finalisation de la syntaxe :
   * *Option A — Suite de `M1` (`CV CV ...`) :* transcription la plus fidèle à la prononciation d'origine, à condition d'éviter toute collision avec le marqueur `$fin` de la chaîne. * *Option B — Adaptation en `M2` / `M3` / `M4` :* léger ajustement vocalique (voyelle initiale longue et finale contrainte), garantissant l'absence totale de `M1` à l'intérieur de `$id`.

### 5.3. Tolérance à l'écrit

À l'écrit uniquement, une citation brute entre guillemets peut être tolérée derrière le constructeur `$id` (par exemple `$id "Strasbourg"`). Elle correspond à l'oral à sa forme phonologiquement et morphologiquement adaptée.

---

## 6. Points ouverts (interface avec la syntaxe)

Ce document pose les mécanismes lexicaux à un niveau symbolique. Leur concrétisation dépendra des choix arrêtés dans le futur mémo de **syntaxe** :

1. **Budget des 60 particules `M1` :** répartition entre constructeurs (`$m`, `$id`, constructeurs de graphes), séparateurs, terminateurs (`$fin`), projecteurs de rôles et marqueurs circonstanciels. 2. **Ordre interne des chaînes `$m` :** déterminer si le noyau sémantique est en tête (*noyau + déterminant*) ou en fin de chaîne (*déterminant + noyau*, façon chinois).
3. **Inventaire exact des rôles sémantiques :** dresser la liste minimale et suffisante des projecteurs (`$agent`, `$patient`, `$événement`, `$lieu`, `$instrument`, etc.). 4. **Règles de clôture de `$m` et `$id` :** préciser dans quels cas le terminateur `$fin` est obligatoire ou élidable, et trancher entre l'option A et l'option B pour la morphologie des noms propres adaptés.

---

*Nuudiri — Copyright (C) 2014-2026 Lucas Borboleta*
