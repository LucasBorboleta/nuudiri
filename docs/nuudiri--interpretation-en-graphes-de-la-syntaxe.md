# Nuudiri : interprétation en graphes de la syntaxe

> *Statut : Ébauche / document de travail*

## Introduction

Le **Nuudiri** est une langue construite conçue selon une approche d'ingénierie linguistique. Contrairement aux grammaires descriptives des langues naturelles, ce document spécifie le Nuudiri comme un **langage d'instructions** opérant sur une représentation symbolique partagée par les locuteurs.  Cette approche s'inspire librement du mouvement des grammaires de dépendance initié par la **Syntaxe structurale de Lucien Tesnière**.

> **Licence :** Nuudiri, une langue construite. Copyright (C) 2015-2026 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) — Licence Creative Commons BY-NC-SA. ![](../pictures/CC-BY-NC-SA.png)

### Principes directeurs
* **Auto-ségrégation lexicale :** La phonologie et la morphologie (schémas $M_1$ à $M_4$ décrits dans un [document dédié](./nuudiri--une-morphologie-isolant-automatiquement-les-mots.md)) garantissent l'isolation automatique des mots dans le flux sonore.
* **Invariabilité morphologique :** Les lexèmes sont strictement invariables ; toute relation grammaticale est portée par la structure.
* **Non-ambiguïté syntaxique et grammaticale :** Chaque énoncé possède une dérivation unique et une interprétation déterministe sur le plan grammatical, c'est-à-dire quant aux relations entre les entités décrites.
* **Arguments implicites résolus :** Des arguments implicites pourraient être permis grâce à la gestion explicite de contextes (ça reste à décider). Ce principe reproduirait l'économie d'effort des locuteurs tout en leur offrant des leviers d'attention et d'emphase.
* **Délimitation explicite des schémas :** Utilisation de particules en préposition (constructeurs), en postposition interne (séparateurs d'arguments `$a`) et en postposition finale (clôtures `$e`).
* **Limitation de la récursivité :** La syntaxe privilégie des mécanismes linéaires et contextuels pour éviter l'empilement récursif de schémas emboîtés, tout en conservant la capacité de représenter des structures complexes. Il ne s'agit pas de faire parler les locuteurs dans un langage de programmation à la Lisp ! Toutefois, certains emboîtements bien définis et limités sont permis, là encore, pour soutenir un principe d'économie d'effort des locuteurs.
* **Indépendance vis-à-vis des langues naturelles :** Les choix architecturaux sont guidés par la clarté logique et cognitive plutôt que par le calque des langues existantes — même si l'on retrouvera, par convergence, des mécanismes présents dans certaines langues naturelles.

### Architecture générale : le Tableau Noir et la Machine Virtuelle
L'interprétation d'un discours en Nuudiri repose sur la synchronisation entre les interlocuteurs de deux espaces :
1. **Le Tableau Noir (*Blackboard*) :** L'espace de représentation symbolique (analogue à une zone de dessin). Il contient un **univers de graphes emboîtés**, mouvant et en construction permanente.
2. **Le Contexte d'Exécution (Machine Virtuelle) :** Un ensemble de registres et de pointeurs (thèmes, foyer d'attention, tampons d'attente) qui mémorisent les étapes de construction et permettent de relier les instructions linéaires aux éléments déjà tracés sur le tableau noir.

---

## 1. L'Univers des Graphes Emboîtés (Modèle Grammatical)

Avant de définir le jeu d'instructions (les constructeurs syntaxiques), nous définissons les objets mathématiques qui se dessinent sur le Tableau Noir.

### 1.1. Primitives et inspiration théorique
Notre guide historique pour cette modélisation — bien que nous nous en écarterons sur plusieurs points d'ingénierie — est la **syntaxe structurale de Lucien Tesnière** (grammaire de dépendance et notion de *stemma*), où le verbe constitue le **nœud régissant** qui commande ses subordonnés. Nous utilisons toutefois la terminologie grammaticale usuelle (**Sujet**, **Verbe**, **Objet**, **Qualificatif**, **Circonstant**) comme étiquettes principales.

L'univers grammatical sur le tableau noir est un graphe orienté hiérarchique $\mathcal{U} = (V, E, \mathcal{G})$ composé de :
* **Nœuds atomiques ($v \in V$) :** Représentent des concepts, des entités ou des prédicats instanciés (ex. : `manger`, `homme`, `pomme`). Chaque instanciation crée un identifiant unique (`n1`, `n2`, etc.), permettant de distinguer deux occurrences d'un même concept ou de pointer plusieurs fois vers la même instance.
* **Arcs orientés et étiquetés ($e \in E$) :** Relient un nœud régissant à un élément subordonné (nœud ou sous-graphe) en précisant sa fonction (`sujet`, `objet`, `qual`, `temps`, etc.). On distingue deux catégories d'arcs :
  * *Les arcs directs :* posés explicitement par l'acte de parole courant.
  * *Les arcs de coréférence (ou de résolution) :* déduits par la machine virtuelle lors de la résolution d'un argument implicite, d'une reprise thématique ou d'une anaphore.
* **Graphes emboîtés ($g \in \mathcal{G}$) :** Un sous-graphe délimité (une « boîte » sur le tableau noir) regroupant un ensemble de nœuds et d'arcs.
  * *Réification :* Tout graphe $g \in \mathcal{G}$ peut servir de sommet (source ou cible) pour un arc situé à un niveau supérieur, permettant de qualifier ou de situer une relation entière.
  * *Perméabilité des frontières :* Le mécanisme de mise en boîte autorise aussi bien le **pointage global** de la boîte entière depuis l'extérieur que le **pointage direct d'un nœud interne** à une boîte depuis l'extérieur (coréférence et reprise thématique).

#### Horodatage pragmatique des actes de construction
Afin de capturer la dynamique pragmatique du discours (progression thématique, ajouts tardifs, focus d'attention et récence), chaque opération élémentaire effectuée sur le Tableau Noir reçoit une **étiquette temporelle discrète** ($t_0, t_1, t_2, \dots \in \mathbb{N}$) correspondant à l'horloge des actes d'énonciation (à ne pas confondre avec le temps grammatical interne à l'énoncé) :
* **Création d'un nœud ($v@t_k$) :** enregistre l'instant d'introduction du référent dans le discours.
* **Pose d'un arc direct ou de coréférence ($e@t_k$) :** enregistre l'instant où la relation est assertée ou résolue.
* **Mise en boîte ($g@t_k$) :** enregistre l'instant où un ensemble d'éléments est encapsulé en un sous-graphe réifié.

Ce modèle de temps discret induit un **ordre total** sur les étapes de construction du graphe, permettant aux interlocuteurs de conserver la trace exacte du cheminement discursif.

---

### 1.2. Validation sur des cas d'école

Sur le plan **grammatical** (le graphe non horodaté), `$svo`, `$vso` et `$osv` produisent exactement la même topologie ; sur le plan **pragmatique**, ils se distinguent par l'ordre d'apparition des nœuds (`n1`, `n2`, `n3`) et par l'instant exact où la machine virtuelle peut tracer les arcs.

---

#### Cas 1 : Le schéma Sujet-Verbe-Objet (`$svo`), ses variantes (`$vso`, `$osv`) et l'horodatage pragmatique

> **Énoncé cible :** « Un homme mange une pomme. »

Le constructeur `$svo` correspond au schéma canonique **Sujet-Verbe-Objet**. Ses variantes `$vso` (Verbe-Sujet-Objet) et `$osv` (Objet-Sujet-Verbe) permettent au locuteur de moduler l'emphase en plaçant respectivement l'action ou le patient en tête d'énoncé.

D'un point de vue **strictement grammatical** (topologie du graphe), ces trois syntaxes construisent la même relation : le **Verbe** (`manger`) est le nœud racine, d'où partent deux arcs vers le **Sujet** (`homme`, *prime actant* chez Tesnière) et l'**Objet** (`pomme`, *second actant*).

En revanche, l'**horodatage pragmatique** (`@t1`, `@t2`, `@t3`, `@t4`) révèle la différence dynamique entre les trois énoncés :

* Chaque mot lexical instancie un nœud à son instant d'énonciation (`@t1`, `@t2`, `@t3`).
* Un arc ne peut être tracé sur le Tableau Noir que lorsque ses deux extrémités (le verbe régissant et l'argument) existent.
* La clôture `$e` finalise et encapsule la boîte (`g1 @t4`).

##### 1.1. Forme canonique `$svo` (Sujet $\rightarrow$ Verbe $\rightarrow$ Objet)

* *Syntaxe :* `$svo homme $a manger $a pomme $e`
* *Chronologie :* `homme` est introduit en premier (`@t1`) et mis en attente. À l'arrivée de `manger` (`@t2`), l'arc `sujet` est aussitôt tracé (`@t2`). À l'arrivée de `pomme` (`@t3`), l'arc `objet` est tracé (`@t3`). La particule `$e` ferme la boîte (`g1 @t4`).

```mermaid
flowchart TD
    subgraph g1 [g1 @t4 - Schema svo]
        n2(n2 manger @t2) -->|sujet @t2| n1(n1 homme @t1)
        n2 -->|objet @t3| n3(n3 pomme @t3)
    end

```

##### 1.2. Variante verbale `$vso` (Verbe $\rightarrow$ Sujet $\rightarrow$ Objet)

* *Syntaxe :* `$vso manger $a homme $a pomme $e`
* *Chronologie :* Le nœud racine `manger` est posé dès `@t1`. Chaque argument est immédiatement rattaché au fil de l'eau sans mise en attente : `homme` à `@t2`, puis `pomme` à `@t3`. La clôture `$e` ferme la boîte (`g1 @t4`).

```mermaid
flowchart TD
    subgraph g1 [g1 @t4 - Schema vso]
        n1(n1 manger @t1) -->|sujet @t2| n2(n2 homme @t2)
        n1 -->|objet @t3| n3(n3 pomme @t3)
    end

```

##### 1.3. Variante objectale `$osv` (Objet $\rightarrow$ Sujet $\rightarrow$ Verbe)

* *Syntaxe :* `$osv pomme $a homme $a manger $e`
* *Chronologie :* L'objet `pomme` (`@t1`) puis le sujet `homme` (`@t2`) sont posés en attente sur le Tableau Noir (effet de mise en relief et de suspens). Ce n'est qu'à l'arrivée du verbe `manger` (`@t3`) que les deux arcs `sujet` et `objet` sont simultanément tracés (`@t3`), avant la fermeture de la boîte (`g1 @t4`).

```mermaid
flowchart TD
    subgraph g1 [g1 @t4 - Schema osv]
        n3(n3 manger @t3) -->|sujet @t3| n2(n2 homme @t2)
        n3 -->|objet @t3| n1(n1 pomme @t1)
    end

```

#### Cas 2 : Les chaînes de qualification (`$x`, `$q`) et leur emboîtement dans `$svo`

Ce cas illustre deux mécanismes complémentaires :
1. **La construction autonome d'une chaîne de qualification (`$x`, `$q`)** et ses règles d'élision des particules.
2. **L'emboîtement d'une chaîne de qualification** comme argument à l'intérieur d'un schéma prédicatif (`$svo`).

D'un point de vue logique, chaque qualificatif (épithète ou adverbe chez Tesnière) agit comme un **prédicat unaire** dont l'argument est le nœud qualifié : « petit homme » s'interprète comme $\text{petit}(\text{homme})$, et « très grand » comme $\text{très}(\text{grand})$. Conformément à la règle générale du Tableau Noir (**tout arc va de l'opérateur vers son argument**), chaque qualificatif pointe vers l'élément qu'il modifie via l'arc étiqueté **`qual`** (lu « qualifie »).

##### 2.1. Mécanique des chaînes de qualification autonomes

La syntaxe générale d'une chaîne de qualification est :
`$x <tête> $q <qual_1> <qual_2> ... $q <qual'_1> <qual'_2> ... $e`

Deux règles d'associativité régissent l'interprétation :
* **Juxtaposition (associativité à droite) :** Dans `grand très`, le dernier terme qualifie le précédent (`très` $\xrightarrow{\text{qual}}$ `grand`), lequel qualifie la tête (`grand` $\xrightarrow{\text{qual}}$ `chapeau`).
* **Séparateur `$q` (ramification parallèle) :** Chaque occurrence de `$q` rattache une nouvelle branche indépendante directement au nœud tête (`chapeau`).

Pour alléger le discours, la grammaire autorise l'**élision contrôlée** des particules :
* L'encadrement `$x ... $e` peut être omis (les deux particules sont alors omises ensemble).
* La première occurrence de `$q` (juste après le nœud tête) peut être omise.

**Exemple A (chaîne simple) :** « un petit homme »
* *Forme explicite complète :* `$x homme $q petit $e`
* *Forme abrégée (sans `$x`/`$e` ni premier `$q`) :* `homme petit`

```mermaid
flowchart TD
    n1(n1 homme)
    q1[q1 petit] -->|qual| n1
```

**Exemple B (chaîne ramifiée et composée) :** « un très grand chapeau vert clair »
* *Forme explicite complète :* `$x chapeau $q grand très $q vert clair $e`
* *Forme abrégée (omission du premier `$q`) :* `$x chapeau grand très $q vert clair $e`
* *Forme minimale (omission de `$x`, `$e` et du premier `$q`) :* `chapeau grand très $q vert clair`

*(Note : dans cette chaîne, la particule `$q` avant `vert` est obligatoire pour éviter que `vert` ne qualifie `très`).*

```mermaid
flowchart TD
    n1(n1 chapeau)
    q1[q1 grand] -->|qual| n1
    q2[q2 très] -->|qual| q1
    q3[q3 vert] -->|qual| n1
    q4[q4 clair] -->|qual| q3
```

##### 2.2. Emboîtement des chaînes de qualification dans le schéma `$svo`
> **Énoncé cible :** « Un petit homme porte un très grand chapeau vert clair. »

Lorsqu'un argument d'un schéma prédicatif (`$svo`, `$vso`, `$osv`) est un syntagme qualifié, la chaîne de qualification s'insère directement à la position de cet argument (délimitée par `$a` et `$e`).

* *Variante 1 — Forme explicite (toutes particules apparentes) :*  
  `$svo $x homme $q petit $e $a porter $a $x chapeau $q grand très $q vert clair $e $e`
* *Variante 2 — Forme semi-abrégée (maintien des `$x ... $e` d'emboîtement, omission des premiers `$q`) :*  
  `$svo $x homme petit $e $a porter $a $x chapeau grand très $q vert clair $e $e`
* *Variante 3 — Forme compacte (omission des `$x ... $e` grâce aux bornes `$a` et `$e` du schéma englobant) :*  
  `$svo homme petit $a porter $a chapeau grand très $q vert clair $e`

**Graphe résultant sur le Tableau Noir (identique pour les trois variantes) :**

```mermaid
flowchart TD
    subgraph g1 [g1 Prédication qualifiée]
        n1(n1 porter) -->|sujet| n2(n2 homme)
        n1 -->|objet| n3(n3 chapeau)

        q1[q1 petit] -->|qual| n2
        q2[q2 grand] -->|qual| n3
        q3[q3 très] -->|qual| q2
        q4[q4 vert] -->|qual| n3
        q5[q5 clair] -->|qual| q4
    end
```

---

#### Cas 3 : La coréférence par recherche récente (`$lst`)

Le constructeur **`$lst`** (*last*) permet de désigner un nœud déjà présent sur le Tableau Noir en exploitant l'horodatage pragmatique (`@t_k`).

* **Dualité avec `$x` :** `$lst` suit exactement la même syntaxe qu'une chaîne de qualification `$x` (avec la même règle d'élision du premier `$q`, et du `$e` final lorsqu'il est borné par un `$a` ou un `$e` englobant) :
  ```text
  $lst <tête> [$q <qual_1> ... ] [$e]
  ```
* **Filtrage vs Construction :** contrairement à `$x` qui *crée* de nouveaux nœuds et arcs `qual`, `$lst` *filtre* l'existant. La Machine Virtuelle remonte la ligne d'horodatage `@t_k` en arrière et retourne le nœud le plus récent portant `<tête>` et vérifiant l'ensemble des qualifications demandées.

> **Énoncé cible :** « Un grand homme mange une pomme. Un petit homme mange une poire. Le grand homme regarde la pomme. »

* *À $t_1$ :* `$svo homme grand $a manger $a pomme $e` $\rightarrow$ crée `g1 @t1` avec `n1: homme` (qualifié par `grand`), `v1: manger`, `n2: pomme`.
* *À $t_2$ :* `$svo homme petit $a manger $a poire $e` $\rightarrow$ crée `g2 @t2` avec `n3: homme` (qualifié par `petit`), `v2: manger`, `n4: poire`.
* *À $t_3$ :* `$svo $lst homme grand $a regarder $a $lst pomme $e` $\rightarrow$ crée `g3 @t3` avec `v3: regarder`. Pour le sujet, `$lst homme grand` remonte le temps, ignore `n3` (qui est `petit`) et pointe sur `n1`. Pour l'objet, `$lst pomme` pointe sur `n2`.

```mermaid
flowchart TD
    subgraph g1 [g1 @t1]
        v1(v1 manger @t1) -->|sujet| n1(n1 homme @t1)
        v1 -->|objet| n2(n2 pomme @t1)
        q1[grand @t1] -->|qual| n1
    end
    subgraph g2 [g2 @t2]
        v2(v2 manger @t2) -->|sujet| n3(n3 homme @t2)
        v2 -->|objet| n4(n4 poire @t2)
        q2[petit @t2] -->|qual| n3
    end
    subgraph g3 [g3 @t3]
        v3(v3 regarder @t3)
    end

    v3 -.->|sujet coref @t3| n1
    v3 -.->|objet coref @t3| n2
```

---

#### Cas 4 : Les registres nommés à la volée (`$sto`, `$rcl`)

Pour éviter les recherches par filtrage ou les répétitions de syntagmes longs, la Machine Virtuelle dispose d'une **table associative de registres globaux** (clé $\rightarrow$ nœud), inscrite sur le Tableau Noir :

* **`$sto <clé>` (*store*) :** placé en fin d'argument, il mémorise le nœud tête de cet argument sous l'étiquette `<clé>`. Toute nouvelle assignation sur une `<clé>` déjà utilisée écrase la référence précédente (l'historique reste néanmoins traçable via `@t_k`).
* **`$rcl <clé>` (*recall*) :** rappelle le nœud actuellement stocké sous `<clé>` et trace un arc de coréférence vers lui.
* **Contrainte syntaxique :** `<clé>` est strictement **un seul mot** (classificateur sémantique, nom de rôle, nombre, etc. — la typologie des clés reste ouverte à ce stade).
* **Orthogonalité :** `$rcl <clé>` se comporte comme un lexème ordinaire ; il peut être qualifié normalement (ex. `$rcl humain fatigué`) et les séparateurs `$a` restent obligatoires.

> **Énoncé cible :** « Un homme mange une pomme rouge. Il l'aime beaucoup. »

* *À $t_1$ :* `$svo homme $sto humain $a manger $a pomme rouge $sto fruit $e` $\rightarrow$ crée `g1 @t1` et enregistre `registre["humain"] = n1` et `registre["fruit"] = n2`.
* *À $t_2$ :* `$svo $rcl humain $a aimer beaucoup $a $rcl fruit $e` $\rightarrow$ crée `g2 @t2` avec `v2: aimer` (qualifié par `beaucoup`) et résout les deux actants vers `n1` et `n2`.

```mermaid
flowchart TD
    subgraph reg [Registres @t1]
        r1["humain : n1"]
        r2["fruit : n2"]
    end
    subgraph g1 [g1 @t1]
        v1(v1 manger @t1) -->|sujet| n1(n1 homme @t1)
        v1 -->|objet| n2(n2 pomme @t1)
        q1[rouge @t1] -->|qual| n2
    end
    subgraph g2 [g2 @t2]
        v2(v2 aimer @t2)
        q2[beaucoup @t2] -->|qual| v2
    end

    v2 -.->|sujet coref @t2| n1
    v2 -.->|objet coref @t2| n2
```

---

#### Cas 5 : La thématisation pragmatique (`$abo`)

Le constructeur **`$abo`** (*about*) a un rôle purement **pragmatique** (proche de la thématisation en japonais) : il permet de poser explicitement un décor ou des personnages sur le Tableau Noir *avant* d'énoncer les prédications qui les concernent.  

* **Découplage :** `$abo` instancie des nœuds (éventuellement qualifiés) dans une boîte thématique horodatée. Il ne possède pas de mécanique de coréférence propre : il s'appuie directement sur `$sto`/`$rcl` (ou sur `$lst`) pour les reprises ultérieures. 
* **Souplesse de ré-thématisation :** rien n'interdit d'utiliser `$rcl` ou `$lst` à l'intérieur d'un nouveau `$abo` pour conserver un personnage déjà introduit tout en renouvelant le reste de la scène.

> **Énoncé cible :** « À propos d'un homme et d'une pomme. Il la mange. À propos de cet homme et d'un chien. Il le caresse. »

* *À $t_1$ (Thème 1) :* `$abo homme $sto humain $a pomme $sto fruit $e` $\rightarrow$ instancie `n1: homme` (`humain`) et `n2: pomme` (`fruit`).
*  *À $t_2$ (Prédication 1) :* `$svo $rcl humain $a manger $a $rcl fruit $e` $\rightarrow$ relie `n1` et `n2` via `manger`. 
*  *À $t_3$ (Thème 2) :* `$abo $rcl humain $a chien $sto animal $e` $\rightarrow$ remet `n1` au premier plan et introduit `n3: chien` (`animal`).
* *À $t_4$ (Prédication 2) :* `$svo $rcl humain $a caresser $a $rcl animal $e` $\rightarrow$ relie `n1` et `n3` via `caresser`.

```mermaid
flowchart TD
    subgraph reg [Registres]
        r1["humain : n1 (@t1)"]
        r2["fruit : n2 (@t1)"]
        r3["animal : n3 (@t3)"]
    end

    subgraph abo1 [abo1 @t1 - Thème 1]
        n1(n1 homme @t1)
        n2(n2 pomme @t1)
    end

    subgraph g1 [g1 @t2]
        v1(v1 manger @t2)
    end

    subgraph abo2 [abo2 @t3 - Thème 2]
        n3(n3 chien @t3)
    end

    subgraph g2 [g2 @t4]
        v2(v2 caresser @t4)
    end

    v1 -.->|sujet coref @t2| n1
    v1 -.->|objet coref @t2| n2

    abo2 -.->|thème coref @t3| n1

    v2 -.->|sujet coref @t4| n1
    v2 -.->|objet coref @t4| n3
```

---

#### Cas 6 : Les boîtes de contexte nommées (`$opn`, `$cls`)

Pour regrouper un ensemble d'énoncés au sein d'une même unité discursive (une scène, un épisode, un récit, une hypothèse) sans recourir à des parenthèses anonymes difficiles à suivre à l'oral, le Nuudiri introduit une paire de macro-délimiteurs : **`$opn`** (*open*) et **`$cls`** (*close*).

* **Clé sémantique obligatoire :** contrairement à la micro-clôture anonyme `$e` (qui ferme les schémas locaux `$svo`, `$x`, `$pre`, `$post`), `$opn` et `$cls` prennent obligatoirement en argument une **clé lexicale en un seul mot** (`M2`) porteuse de sens (ex. : `enfance`, `rêve`, `récit`) :
  ```text
  $opn <clé> ... $cls <clé>
  ```
* **Enregistrement automatique dans les registres :** dès que `$cls <clé>` ferme la boîte de contexte, la Machine Virtuelle enregistre automatiquement cette boîte réifiée dans la table associative (`$sto`/`$rcl`) sous l'étiquette `<clé>`. Il devient alors possible de désigner l'ensemble de la scène plus tard dans le discours via `$rcl <clé>`.
* **Emboîtement maîtrisé :** les contextes peuvent s'emboîter (une boîte de contexte peut en contenir une autre), bien que la profondeur d'emboîtement soit encouragée à rester faible pour préserver la lisibilité cognitive. L'usage de clés sémantiques évite de compter les niveaux : le locuteur associe naturellement chaque `$cls <clé>` au `$opn <clé>` correspondant.
* **Caractère optionnel :** pour des prédications simples et autonomes, l'encadrement `$opn ... $cls` n'est pas nécessaire.

> **Énoncé cible :** « [Début journée] J'ai mangé une pomme. [Début rêve] Un chien volait. [Fin rêve] [Fin journée] J'aime ce rêve. »

* *Ouverture de `journée` :* `$opn journée`
* *Prédication 1 :* `$svo $me $a manger $a pomme $e`
* *Contexte emboîté `rêve` :* `$opn rêve $svo chien $a voler $e $cls rêve` $\rightarrow$ ferme `rêve` et l'enregistre sous `registre["rêve"]`.
* *Fermeture de `journée` :* `$cls journée` $\rightarrow$ ferme `journée` et l'enregistre sous `registre["journée"]`.
* *Reprise ultérieure :* `$svo $me $a aimer $a $rcl rêve $e` $\rightarrow$ pointe directement sur la boîte `rêve`.

```mermaid
flowchart TD
    subgraph reg [Registres]
        r1["rêve : ctx_r"]
        r2["journée : ctx_j"]
    end

    subgraph ctx_j [ctx_j : journée]
        subgraph g1 [g1]
            v1(manger) -->|sujet| m1([$me])
            v1 -->|objet| n1(pomme)
        end

        subgraph ctx_r [ctx_r : rêve]
            subgraph g2 [g2]
                v2(voler) -->|sujet| n2(chien)
            end
        end
    end

    subgraph g3 [g3]
        v3(aimer) -->|sujet| m2([$me])
    end

    v3 -.->|objet coref| ctx_r
```

---

#### Cas 7 : Les circonstants complexes à portée locale (`$pre`, `$post`)

Pour situer une **prédication unique** dans le temps, l'espace, la cause ou la manière — notamment lorsque le circonstant est lui-même un syntagme complexe ou une proposition complète —, le Nuudiri utilise deux constructeurs symétriques : **`$pre`** (circonstant antéposé) et **`$post`** (circonstant postposé).

* **Relation portée par le lexique (`M2`) :** afin d'économiser le budget des particules `M1`, la nature de la relation circonstancielle (`temps`, `lieu`, `cause`, `avant`, `après`, etc.) est un lexème ordinaire placé en premier argument :
  ```text
  $pre <relation> $a <circonstant complexe> $e
  <bloc principal>
  $post <relation> $a <circonstant complexe> $e
  ```
* **Portée strictement locale :** plusieurs `$pre` peuvent se succéder avant le bloc principal, et plusieurs `$post` peuvent se succéder après. Tous se rattachent en parallèle à **un unique bloc principal** (limité aux schémas prédicatifs `$svo`, `$vso`, `$osv`), coincé entre le dernier `$pre` et le premier `$post`.
* **Autonomie :** ce mécanisme fonctionne de façon autonome pour une phrase isolée, sans nécessiter l'ouverture d'une boîte de contexte `$opn ... $cls` (tout en pouvant naturellement apparaître à l'intérieur d'un contexte).

> **Énoncé cible :** « Quand j'étais enfant, et que j'habitais à la campagne, je buvais du lait, chaque matin, avant de commencer la journée. »

* *Circonstant antéposé 1 :* `$pre temps $a $svo $me $a être-enfant $e $e` $\rightarrow$ crée `g1` et la place en attente.
* *Circonstant antéposé 2 :* `$pre temps $a $svo $me $a habiter $a campagne $e $e` $\rightarrow$ crée `g2` et la place en attente.
* *Bloc principal :* `$svo $me $a boire $a lait $e` $\rightarrow$ crée `g3` et rattache immédiatement `g1` et `g2` vers `g3` (`temps`).
* *Circonstant postposé 1 :* `$post temps $a matin chaque $e` $\rightarrow$ crée `g4` et la rattache vers `g3` (`temps`).
* *Circonstant postposé 2 :* `$post avant $a $svo $me $a commencer $a journée $e $e` $\rightarrow$ crée `g5` et la rattache vers `g3` (`avant`).

*(Note graphique : pour la lisibilité, les horodatages, les identifiants de nœuds et la fusion des coréférences vers `$me` sont omis dans ce diagramme.)*

```mermaid
flowchart TD
    subgraph g1 [g1 - $pre 1]
        v1(être-enfant) -->|sujet| m1([$me])
    end

    subgraph g2 [g2 - $pre 2]
        v2(habiter) -->|sujet| m2([$me])
        v2 -->|objet| n1(campagne)
    end

    subgraph g3 [g3 - Bloc principal]
        v3(boire) -->|sujet| m3([$me])
        v3 -->|objet| n2(lait)
    end

    subgraph g4 [g4 - $post 1]
        n3(matin)
        q1[chaque] -->|qual| n3
    end

    subgraph g5 [g5 - $post 2]
        v4(commencer) -->|sujet| m4([$me])
        v4 -->|objet| n4(journée)
    end

    g1 -->|temps| g3
    g2 -->|temps| g3
    g4 -->|temps| g3
    g5 -->|avant| g3
```

---

#### Cas 8 : La qualification d'un contexte par incise (`$ins`)

Lorsqu'un locuteur se trouve à l'intérieur d'une boîte de contexte ouverte (`$opn <clé> ... $cls <clé>`), il a souvent besoin de qualifier **l'ensemble de la scène** (cadre temporel, lieu, météo, ambiance) plutôt qu'une seule prédication isolée. C'est le rôle du constructeur **`$ins`** (*insert*), qui forme un trio cohérent avec `$pre` et `$post`.

* **Orthogonalité syntaxique :** `$ins` utilise exactement la même signature que `$pre` et `$post` :
  ```text
  $ins <relation> $a <circonstant complexe>$e
  ```
* **Placement libre (entrelacement) :** contrairement à `$pre`/`$post` qui encadrent une prédication unique, les incises `$ins` peuvent être énoncées **avant**, **après**, ou **entrelacées** avec les prédications principales du contexte. Comme la boîte de contexte existe déjà dès `$opn`, la Machine Virtuelle rattache immédiatement chaque `$ins` sans tampon d'attente.
* **Portée en cas d'emboîtement :** `$ins` qualifie toujours le contexte actif le plus interne.
* **Représentation graphique :** chaque boîte de contexte contient un nœud ancre générique **`([$ctx])`** représentant la scène elle-même ; tous les circonstants introduits par `$ins` pointent vers cette ancre.

> **Énoncé cible :** « [Début balade] Dimanche dernier, j'ai marché. Il pleuvait. J'ai vu un cerf. C'était dans une grande forêt. [Fin balade] »

* *Ouverture du contexte :* `$opn balade` $\rightarrow$ crée la boîte `ctx_b` et son ancre interne `$ctx`.
* *Incise 1 (au début) :* `$ins temps $a dimanche dernier $e` $\rightarrow$ crée `c1` et pointe vers `$ctx` (`temps`).
* *Prédication principale 1 :* `$svo $me $a marcher $e` $\rightarrow$ crée `g1` dans `ctx_b`.
* *Incise 2 (entrelacée) :* `$ins météo $a $svo pluie $a tomber $e $e` $\rightarrow$ crée `c2` et pointe vers `$ctx` (`météo`).
* *Prédication principale 2 :* `$svo $me $a voir $a cerf $e` $\rightarrow$ crée `g2` dans `ctx_b`.
* *Incise 3 (en fin de scène) :* `$ins lieu $a forêt grand $e` $\rightarrow$ crée `c3` et pointe vers `$ctx` (`lieu`).
* *Fermeture du contexte :* `$cls balade` $\rightarrow$ clôt `ctx_b` et l'enregistre sous `registre["balade"]`.

```mermaid
flowchart TD
    subgraph reg [Registres]
        r1["balade : ctx_b"]
    end

    subgraph ctx_b [ctx_b : balade]
        anchor([$ctx])

        subgraph c1 [c1 - $ins 1]
            n1(dimanche)
            q1[dernier] -->|qual| n1
        end

        subgraph g1 [g1]
            v1(marcher) -->|sujet| m1([$me])
        end

        subgraph c2 [c2 - $ins 2]
            v2(tomber) -->|sujet| n2(pluie)
        end

        subgraph g2 [g2]
            v3(voir) -->|sujet| m2([$me])
            v3 -->|objet| n3(cerf)
        end

        subgraph c3 [c3 - $ins 3]
            n4(forêt)
            q2[grand] -->|qual| n4
        end

        c1 -->|temps| anchor
        c2 -->|météo| anchor
        c3 -->|lieu| anchor
    end
```
