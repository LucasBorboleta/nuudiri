# Nuudiri : interprétation en graphes de la syntaxe

> *Statut : Ébauche / document de travail*

## Introduction

Le **Nuudiri** est une langue construite conçue selon une démarche d'ingénierie linguistique, guidée par une double perspective :

1. **Sa vocation d'usage et d'enseignement (à terme) :** le Nuudiri est destiné à être parlé, lu et enseigné classiquement comme toute langue vivante, à travers une grammaire pédagogique et descriptive fondée sur l'usage, sans exiger du locuteur ni de l'apprenant la manipulation consciente d'un formalisme informatique.
2. **Sa méthode interne de conception et de validation (objet du présent document) :** avant d'être figée dans une grammaire d'apprentissage, la syntaxe du Nuudiri est élaborée, explorée et éprouvée de manière rigoureuse au travers d'une **correspondance déterministe entre deux niveaux** :
   * la **syntaxe linéaire de surface** (le flux séquentiel des mots et des particules structurales),
   * la **syntaxe profonde**, modélisée sous la forme d'un **univers de graphes emboîtés** inspiré librement des grammaires de dépendance et de la notion de *stemma* de la **Syntaxe structurale de Lucien Tesnière**.

> **Licence :** Nuudiri, une langue construite. Copyright (C) 2015-2026 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) — Licence Creative Commons BY-NC-SA. ![](../pictures/CC-BY-NC-SA.png)

### Principes directeurs
* **Auto-ségrégation morphologique :** La phonologie et la morphologie (schémas $M_1$ à $M_4$ décrits dans un [document dédié](./nuudiri--une-morphologie-isolant-automatiquement-les-mots.md)) garantissent l'isolation automatique des mots dans le flux sonore.
* **Partition syntaxique orthogonale ($W = P \sqcup L$) :** Indépendamment de la classification morphologique ($M_1$–$M_4$), le vocabulaire $W$ du Nuudiri se partitionne en deux ensembles disjoints : l'inventaire fermé des **particules grammaticales ($P$)**, repérées par le préfixe `$` (`$svo`, `$a`, `$e`, `$pre`, `$oth`, `$prv`, etc.), et l'inventaire ouvert des **lexèmes ($L$)** porteurs de contenu sémantique (noms, verbes, qualificatifs, relations, opérateurs et clés). Aucun mot de $L$ ne peut être homophone d'une particule de $P$.
* **Invariabilité morphologique :** Les lexèmes de $L$ sont strictement invariables ; toute relation grammaticale est portée par la structure.
* **Périmètre grammatical strict (arcs et référents de discours) :** La grammaire du Nuudiri ($E_{\text{gram}}$) détermine exclusivement la **topologie des arcs** et la **gestion des référents de discours** (instanciation de nouveaux nœuds, coréférence et promesses : *« s'agit-il d'une nouvelle instance, d'une instance déjà posée ou d'une instance promise ? »*). Elle reste strictement aveugle au lexique et s'arrête devant la sémantique lexicale (ex. distinction massif/dénombrable) ainsi que devant la valeur de vérité (même si le locuteur s'appuie sur le lexique pour valider l'usage des valences ou de `$z`).
* **Non-ambiguïté syntaxique et grammaticale :** Chaque énoncé possède une dérivation unique et une interprétation déterministe sur le plan grammatical, c'est-à-dire quant aux relations et aux coréférences entre les entités décrites.
* **Arguments implicites et ancre thématique :** Une ancre thématique mobile (`$t`, initialisée à `$me` et réaffectée par `$abo`, ou réinitialisée localement à l'ouverture d'un contexte énonciatif `$opnmy`) ainsi qu'une mémoire implicite par tête lexicale (`$oth`, `$prv`) assurent l'économie d'effort sans consulter le lexique. Les autres inférences implicites (ellipses contextuelles, gestuelle, savoirs partagés) relèvent des couches sémantique et corporelle cohabitant sur le Tableau Noir (section 1.1), hors du champ strict de la Machine Virtuelle grammaticale.
* **Délimitation explicite des schémas :** Utilisation de particules en préposition (constructeurs), en postposition interne (séparateurs d'arguments `$a`) et en postposition finale (clôtures `$e` et `$esto`).
* **Limitation de la récursivité :** La syntaxe privilégie des mécanismes linéaires et contextuels pour éviter l'empilement récursif de schémas emboîtés, tout en conservant la capacité de représenter des structures complexes. Il ne s'agit pas de faire parler les locuteurs dans un langage de programmation à la Lisp ! Toutefois, certains emboîtements bien définis et limités sont permis, là encore, pour soutenir un principe d'économie d'effort des locuteurs.
* **Indépendance vis-à-vis des langues naturelles :** Les choix architecturaux sont guidés par la clarté logique et cognitive plutôt que par le calque des langues existantes — même si l'on retrouvera, par convergence, des mécanismes présents dans certaines langues naturelles.

### Architecture générale : le Tableau Noir et la Machine Virtuelle
Pour formaliser et tester le passage de la **syntaxe linéaire de surface** à la **syntaxe profonde en graphes emboîtés**, l'interprétation d'un discours est modélisée comme la synchronisation de deux espaces :
1. **Le Tableau Noir (*Blackboard*) :** L'espace de représentation de la syntaxe profonde (analogue à une zone de dessin). Il contient un **univers de graphes emboîtés**, mouvant et en construction permanente.
2. **Le Contexte d'Exécution (Machine Virtuelle) :** L'automate sans pile syntaxique (doté de loci référentiels, d'un cache LIFO de profondeur 2 par tête lexicale, de pointeurs de thèmes et de tampons d'attente) qui traduit la chaîne linéaire de surface en opérations de construction sur le Tableau Noir.

---

## 1. Le Modèle Formel : Tableau Noir et Machine Virtuelle

Avant de définir le jeu d'instructions (les constructeurs syntaxiques), nous définissons les objets mathématiques qui se dessinent sur le Tableau Noir ainsi que la dynamique temporelle de leur construction.

### 1.1. Primitives graphiques et ancres permanentes
Notre guide historique pour cette modélisation — bien que nous nous en écarterons sur plusieurs points d'ingénierie — est la **syntaxe structurale de Lucien Tesnière** (grammaire de dépendance et notion de *stemma*), où le verbe constitue le **nœud régissant** qui commande ses subordonnés. Nous utilisons toutefois la terminologie grammaticale usuelle (**Sujet**, **Verbe**, **Objet**, **Qualificatif**, **Circonstant**) comme étiquettes principales.

L'univers grammatical sur le tableau noir est un graphe orienté hiérarchique $\mathcal{U} = (V, E, \mathcal{G})$ composé de :
* **Nœuds atomiques ($v \in V$) :** Représentent des concepts, des entités ou des prédicats instanciés (ex. : `manger`, `homme`, `pomme`). Chaque instanciation crée un identifiant unique (`n1`, `n2`, etc.), permettant de distinguer deux occurrences d'un même concept ou de pointer plusieurs fois vers la même instance. Pour les têtes lexicales d'actants et de thèmes `$abo`, la coréférence vers la dernière instance est active par défaut, et `$oth` force l'allocation d'une nouvelle instance (section 2.2.1).
* **Arcs orientés et étiquetés ($e \in E$) :** Relient un nœud régissant ou un acte à un élément subordonné (nœud ou sous-graphe) en précisant sa fonction (`subj`, `obj`, `iobj`, `self`, `selves`, `qual`, `mem`, `mod`, `bind`, `about`, `spk`, `addr`, `<relation>`, etc.). Les étiquettes grammaticales fixes de la Machine Virtuelle sont notées en anglais abrégé ; les étiquettes issues directement du lexique (`<relation>`) conservent la langue du lexique. Sur le Tableau Noir, trois couches disjointes coexistent selon la source d'écriture ($E = E_{\text{gram}} \sqcup E_{\text{sem}} \sqcup E_{\text{corp}}$) :
  * **$E_{\text{gram}}$ (machine grammaticale, objet du présent document) :** déterministe, sans pile syntaxique (hors caches référentiels bornés `($oth, $prv)`) et strictement aveugle au lexique sur $W = P \sqcup L$. Elle regroupe les *arcs directs* posés explicitement par la syntaxe et les *arcs de coréférence ou de résolution* (`coref`, `bind`) déduits mécaniquement (`$oth`, `$prv`, `$lst`, `$l1`–`$l3`, `$new`, `$t`, `$ans`, `$opnmy`), ainsi que le marquage pragmatique de raté/lapsus (`slip`, émis par `$fix`).
  * **$E_{\text{sem}}$ (machine sémantique et pragmatique, hors champ syntaxique) :** complète le graphe à partir du lexique (dont les gloses 0-aires de `$z`), des connaissances encyclopédiques et des implicatures conversationnelles ; elle conserve la visibilité des éléments marqués `slip`.
  * **$E_{\text{corp}}$ (communication corporelle et prosodique, hors champ syntaxique) :** intègre le regard, le geste de pointage, la posture et l'intonation (par exemple identifier physiquement l'allocutaire ou résoudre le destinataire d'un salut nu `$z bonjour`).
  * *Cohabitation :* les couches hors champ complètent un graphe grammatical sous-spécifié sans le réécrire silencieusement ; une éventuelle tension (ironie, sous-entendu, lapsus) reste ainsi lisible comme écart entre couches.
* **Graphes emboîtés ($g \in \mathcal{G}$) :** Un sous-graphe délimité (une « boîte » sur le tableau noir) regroupant un ensemble de nœuds et d'arcs.
  * *Réification :* Tout graphe $g \in \mathcal{G}$ peut servir de sommet (source ou cible) pour un arc situé à un niveau supérieur, permettant de qualifier ou de situer une relation entière.
  * *Perméabilité des frontières :* Le mécanisme de mise en boîte autorise aussi bien le **pointage global** de la boîte entière depuis l'extérieur que le **pointage direct d'un nœud interne** à une boîte depuis l'extérieur (coréférence et reprise thématique).
* **Ancres permanentes pré-allouées, cache LIFO, loci référentiels et pointeurs de thème :** Le Tableau Noir maintient en permanence des nœuds déictiques ou structurels directement accessibles sans instanciation préalable, ainsi que des registres de mémoire globale :
  * **`$me` :** déictique désignant le locuteur courant (au niveau racine à $t_0$, ou l'ancre locale `me_k` dans un contexte `$opnmy`, section 2.3.2).
  * **`$you` :** déictique désignant l'allocutaire courant (singulier ou pluriel), toujours distinct de `$me` dans la Machine Virtuelle (dans un monologue où l'on s'adresse à soi-même, l'identification physique relève de $E_{\text{sem}}$ / $E_{\text{corp}}$). Il est réinstancié localement en `you_k` dans un contexte `$opnmy`. `$you` peut servir de tête d'une chaîne de qualification ou d'un agrégat (ex. `$you deux`, `$abo $you Pierre`, `$me $set $you` pour un « nous » inclusif) ; toute qualification posée sur `$you` est **épisodique** (valide à `@t_k` / dans sa boîte `abo_k`) et ne rebaptise pas durablement l'ancre permanente pour la suite du discours.
  * **`$ctx` :** ancre contextuelle permanente présente dès l'ouverture du discours (désignant par défaut la situation d'énonciation courante « ici et maintenant »), et réinstanciée localement à l'ouverture de chaque boîte de contexte (`$opn ... $cls` ou `$opnmy ... $cls`) pour recevoir les prédicats avalents (`$v`) et les circonstants de portée globale (`$ins`).
  * **Piles LIFO par lexème (`$oth`, `$prv`) :** pour chaque lexème utilisé comme tête d'actant (dans `$v`–`$isvo`) ou tête lexicale de `$abo`, la Machine Virtuelle maintient une pile LIFO globale de **profondeur 2** (section 2.2.1), perméable à travers tous les contextes (`$opn`, `$opnmy`) et jamais réinitialisée.
  * **`$l1`, `$l2`, `$l3` :** trois **loci référentiels mobiles** (inspirés des langues signées, section 2.2.3), **initialisés vides à $t_0$**, recyclables à volonté pour suivre jusqu'à trois actants, agrégats ou propositions réifiées en parallèle sans inventer de clés lexicales. Les loci restent globaux et traversent les frontières des contextes `$opn` et `$opnmy`.
  * **`$t` :** ancre thématique mobile globale, **initialisée à `$me` à $t_0$** et réaffectée **uniquement** par `$abo` (vers le nœud racine `r_k` du thème énoncé), ou réinitialisée à `me_k` dans un contexte énonciatif `$opnmy` puis restaurée à `$cls`.
  * **`abo_actif` *(état interne non lexicalisé)* :** cible des arcs pragmatiques `about` émis par `$z`. Il est **initialisé à `$ctx` à $t_0$** (jamais vide), aligné sur le même nœud racine `r_k` que `$t` dès le premier `$abo`, et réinitialisé à `ctx_k` dans un contexte énonciatif `$opnmy` puis restauré à `$cls`. Tout arc `coref` issu de `$t`, du cache LIFO ou d'un locus `$l1`–`$l3` comme tout arc `about` issu de `$z` est figé à l'instant `@t_k` sur le sommet résolu à cet instant (jamais sur un pointeur mutable).
  * **État `suspect` (après `$fix`) :** un locus `$l_i`, `$t`, `abo_actif` ou un sommet de pile `($oth, $prv)` modifié par une unité marquée `slip` bascule à l'état `suspect` (section 2.3.6) ; toute lecture déclenche une erreur jusqu'à réécriture explicite (ou nouvel empilement pour la pile).

### 1.2. Horodatage pragmatique et règles de traçage
Afin de capturer la dynamique pragmatique du discours (progression thématique, ajouts tardifs, focus d'attention et récence), chaque opération élémentaire effectuée sur le Tableau Noir reçoit une **étiquette temporelle discrète** ($t_0, t_1, t_2, \dots \in \mathbb{N}$) correspondant à l'horloge des actes d'énonciation (à ne pas confondre avec le temps grammatical interne à l'énoncé) :
* **Création d'un nœud ($v@t_k$) :** enregistre l'instant d'introduction du référent dans le discours.
* **Pose d'un arc direct ou de coréférence ($e@t_k$) :** enregistre l'instant où la relation est assertée ou résolue.
* **Mise en boîte ($g@t_k$) :** enregistre l'instant où un ensemble d'éléments est encapsulé en un sous-graphe réifié.
* **Marquage de raté / lapsus (`slip @t_k`) :** le Tableau Noir fonctionne en **ajout seul (*append-only*)**. Une auto-réparation `$fix` (section 2.3.6) n'efface aucun nœud, arc ni boîte : elle y appose l'étiquette pragmatique `slip @t_k`, préservant intégralement la chronologie énonciative.

Ce modèle de temps discret induit un **ordre total** sur les étapes de construction du graphe, permettant aux interlocuteurs de conserver la trace exacte du cheminement discursif.

---

## 2. Le Jeu d'Instructions (Constructeurs fondamentaux)

Le jeu d'instructions du Nuudiri s'organise en quatre couches fonctionnelles : le noyau prédicatif et qualificatif (2.1), la mémoire et la coréférence sur le Tableau Noir (2.2), la macro-structuration pragmatique (2.3) et les circonstants complexes (2.4).

### 2.1. Noyau prédicatif et qualification (Les briques élémentaires)

#### 2.1.1. Le système des valences verbales (0 à 3 actants)

##### Principes d'architecture et choix de conception
Plutôt que d'associer chaque verbe du lexique à une signature positionnelle rigide à 4 ou 5 places (comme en Lojban), le Nuudiri organise la prédication autour d'un **noyau fermé de classes relationnelles** fondé sur six décisions :

1. **Plafonnement à 3 actants maximum (ergonomie cognitive) :** à l'instar de la grammaire de dépendance de Tesnière et de la majorité des langues naturelles, un verbe ne régit jamais plus de **3 actants** (`subj`, `obj`, `iobj`). Cette borne évite d'avoir à mémoriser l'ordre de slots périphériques en mémoire de travail.
2. **Complétude expressive par circonstants (`$pre` / `$post`) :** au-delà de 3 participants (contrepartie d'un échange, instrument, bénéficiaire secondaire), les éléments supplémentaires sont rattachés à la boîte prédicative réifiée via des circonstants nommés par un lexème (`contre`, `moyen`, etc.).
3. **Génération déterministe et limitée des variantes :** dans chaque classe, les variantes s'obtiennent par une loi unique — **promouvoir un constituant en position 1 tout en préservant l'ordre relatif des autres** — ce qui contient le nombre de mots-clés grammaticaux tout en modulant le relief pragmatique et en débloquant les contractions (`$at`, `$ata`, `$ate`).
4. **Distinction topologique des arcs :** les étiquettes d'arcs (`subj`, `obj`, `iobj`, `self`, `selves`) garantissent que chaque valence produit un graphe distinct et non ambigu, sans recourir à des arcs parallèles entre deux mêmes sommets.
5. **Loi générale de fusion d'actants (`self` et `selves`) :** les voix réfléchie (`self`) et réciproque (`selves`) opèrent comme une transformation uniforme par identification de rôles :
   * sur une base **divalente** (`s`, `o`), elles fusionnent `s` et `o` sans objet externe (`$ssv`, `$msv`) ;
   * sur une base **trivalente** (`s`, `o`, `i`), elles fusionnent `s` et le tiers actant `i` tout en conservant un objet externe (`$ssvo`, `$msvo`).
6. **Économie lexicale par polysémie valencielle :** un même lexème verbal invariable (`parler`, `laver`, `aider`, `acheter`) modifie son interprétation actancielle selon le constructeur qui l'encadre (intransitif, transitif, réfléchi ou réciproque).

##### Vue d'ensemble des 8 classes prédicatives (20 constructeurs)

| Classe de valence | Canonique | Variantes (promotion en 1) | Étiquettes d'arcs | Exemple |
| :--- | :--- | :--- | :--- | :--- |
| **0 actant (Avalent)** | **`$v`** | — | `subj` → `$ctx` | `$v pleuvoir $e` |
| **1 actant (Monovalent)** | **`$sv`** | **`$vs`** | `subj` | `$sv Paul $a parler $e` |
| **Réfléchi intransitif ($s = o$)** | **`$ssv`** | **`$vss`** | `self` | `$ssv Paul $a laver $e` |
| **Réciproque intransitif ($s \leftrightarrow o$)** | **`$msv`** | **`$vms`** | `selves` ($\times n$) | `$msv Paul $a Marie $a aider $e` |
| **2 actants asymétriques** | **`$svo`** | **`$vso`**, **`$osv`** | `subj`, `obj` | `$svo homme $a manger $a pomme $e` |
| **Réfléchi transitif ($s = i$)** | **`$ssvo`** | **`$vsso`**, **`$ossv`** | `self`, `obj` | `$ssvo Paul $a acheter $a livre $e` |
| **Réciproque transitif ($s \leftrightarrow i$)** | **`$msvo`** | **`$vmso`**, **`$omsv`** | `selves` ($\times n$), `obj` | `$msvo Pierre $a Marie $a échanger $a livre $e` |
| **3 actants (Ditransitif)** | **`$svoi`** | **`$vsoi`**, **`$osvi`**, **`$isvo`** | `subj`, `obj`, `iobj` | `$svoi Pierre $a donner $a livre $a Marie $e` |

---

##### a) Prédicats avalents : `$v` (ancrage sur `$ctx`)
> **Énoncé cible :** « Il pleut. »

Les phénomènes météorologiques ou situationnels sans actant lexicalisé utilisent le constructeur **`$v`** (sans séparateur `$a`). Le verbe instancié branche directement un arc `subj` vers l'ancre contextuelle active **`$ctx`** (la situation d'énonciation par défaut, ou le `$ctx` local d'une boîte `$opn ... $cls` / `$opnmy ... $cls`).

* *Syntaxe :* `$v pleuvoir $e` (3 mots)
* *Chronologie :* `pleuvoir` est instancié (`@t1`) et immédiatement relié à `$ctx` (`@t1`). La clôture `$e` encapsule `g1 @t2`.

```mermaid
flowchart TD
    subgraph g1 ["g1 @t2 - Schéma $v"]
        v1(v1 pleuvoir @t1) -->|subj @t1| ctx([$ctx])
    end
```

##### b) Prédicats monovalents : `$sv` et `$vs`
> **Énoncé cible :** « Paul parle. »

* **Forme canonique `$sv` :** `$sv Paul $a parler $e` (`Paul` est mis en attente à `@t1`, relié à `parler` à `@t2`).
* **Variante verbale `$vs` :** `$vs parler $a Paul $e` (met l'action en relief et débloque les contractions sur le thème actif : `$vs parler $ate` en 3 mots — *« Je parle. »* par défaut dès que `$t = $me` — contre 5 mots pour rappeler un locus, `$vs parler $a $l1 $e`).

```mermaid
flowchart TD
    subgraph g1 ["g1 @t3 - Schéma $sv"]
        v1(v1 parler @t2) -->|subj @t2| n1(n1 Paul @t1)
    end
```

##### c) Prédicats réfléchis intransitifs : `$ssv` et `$vss` (*Self Subject Verb*)
> **Énoncé cible :** « Paul se lave. »

Pour exprimer qu'un actant exerce l'action sur lui-même ($s = o$) sans dupliquer son nœud ni recourir à une coréférence lourde, le Nuudiri utilise **`$ssv`** (et sa variante verbe-initiale **`$vss`**). Le verbe trace un unique arc étiqueté **`self`** vers l'actant, distinguant immédiatement sur le graphe l'auto-action (`self`) de l'intransitif pur (`subj`).

* **Forme canonique `$ssv` :** `$ssv Paul $a laver $e` (5 mots, contre 8 avec coréférence par locus `$svo Paul $l1 $a laver $a $l1 $e`).
* **Variante verbale `$vss` :** `$vss laver $a Paul $e` (permet `$vss laver $ate` en 3 mots — *« Je me lave. »* par défaut — ou `$vss laver $a $l1 $e` en 5 mots).

```mermaid
flowchart TD
    subgraph g1 ["g1 @t3 - Schéma $ssv"]
        v1(v1 laver @t2) -->|self @t2| n1(n1 Paul @t1)
    end
```

##### d) Prédicats symétriques ou réciproques intransitifs : `$msv` et `$vms` (*Many Subjects Verb*)
> **Énoncé cible :** « Paul et Marie s'entraident. » / « Paul, Marie et Luc discutent ensemble. »

Lorsqu'entre $2$ et $n$ participants interagissent à parité sans hiérarchie agent/patient ($s \leftrightarrow o$), le constructeur **`$msv`** (variante verbale **`$vms`**) relie le verbe à chacun des $n$ co-actants par des arcs portant tous la même étiquette **`selves`**. Le sous-graphe produit est topologiquement invariant par permutation des acteurs.

* **Forme canonique `$msv` (2 actants) :** `$msv Paul $a Marie $a aider $e`
* **Extension à $n$ actants :** `$msv Paul $a Marie $a Luc $a discuter $e`
* **Variante verbale `$vms` :** `$vms aider $a Paul $a Marie $e` (débloque `$vms aider $ata $you $e` en 5 mots — *« Nous nous aidons, toi et moi. »* — ou `$vms aider $a $l1 $a $l2 $e` en 7 mots).

```mermaid
flowchart TD
    subgraph g1 ["g1 @t4 - Schéma $msv"]
        v1(v1 aider @t3) -->|selves @t3| n1(n1 Paul @t1)
        v1 -->|selves @t3| n2(n2 Marie @t2)
    end
```

##### e) Prédicats divalents asymétriques : `$svo`, `$vso`, `$osv`
> **Énoncé cible :** « Un homme mange une pomme. »

Le constructeur `$svo` correspond au schéma canonique **Sujet-Verbe-Objet**. Ses variantes `$vso` (Verbe-Sujet-Objet) et `$osv` (Objet-Sujet-Verbe) permettent au locuteur de moduler l'emphase en plaçant respectivement l'action ou le patient en tête d'énoncé.

Dans l'usage oral courant, bien que `$svo` demeure l'ordre structural canonique, la variante `$vso` tend à se neutraliser en ordre non marqué dès que le sujet correspond au thème actif `$t` (par exemple `$vso manger $ata pomme $e`, en 5 mots contre 7 pour `$svo $me $a manger $a pomme $e`).

D'un point de vue **strictement grammatical** (topologie du graphe), ces trois syntaxes construisent la même relation : le **Verbe** (`manger`) est le nœud racine, d'où partent deux arcs vers le **Sujet** (`homme`, *prime actant* chez Tesnière) et l'**Objet** (`pomme`, *second actant*). En revanche, l'**horodatage pragmatique** (`@t1`, `@t2`, `@t3`, `@t4`) révèle la différence dynamique entre les trois énoncés :
* Chaque mot lexical instancie un nœud à son instant d'énonciation (`@t1`, `@t2`, `@t3`).
* Un arc ne peut être tracé sur le Tableau Noir que lorsque ses deux extrémités (le verbe régissant et l'argument) existent.
* La clôture `$e` finalise et encapsule la boîte (`g1 @t4`).

**1. Forme canonique `$svo` (Sujet → Verbe → Objet)**
* *Syntaxe :* `$svo homme $a manger $a pomme $e`
* *Chronologie :* `homme` est introduit en premier (`@t1`) et mis en attente. À l'arrivée de `manger` (`@t2`), l'arc `subj` est aussitôt tracé (`@t2`). À l'arrivée de `pomme` (`@t3`), l'arc `obj` est tracé (`@t3`). La particule `$e` ferme la boîte (`g1 @t4`).

```mermaid
flowchart TD
    subgraph g1 ["g1 @t4 - Schéma $svo"]
        n2(n2 manger @t2) -->|subj @t2| n1(n1 homme @t1)
        n2 -->|obj @t3| n3(n3 pomme @t3)
    end
```

**2. Variante verbale `$vso` (Verbe → Sujet → Objet)**
* *Syntaxe :* `$vso manger $a homme $a pomme $e`
* *Chronologie :* Le nœud racine `manger` est posé dès `@t1`. Chaque argument est immédiatement rattaché au fil de l'eau sans mise en attente : `homme` à `@t2`, puis `pomme` à `@t3`. La clôture `$e` ferme la boîte (`g1 @t4`).

```mermaid
flowchart TD
    subgraph g1 ["g1 @t4 - Schéma $vso"]
        n1(n1 manger @t1) -->|subj @t2| n2(n2 homme @t2)
        n1 -->|obj @t3| n3(n3 pomme @t3)
    end
```

**3. Variante objectale `$osv` (Objet → Sujet → Verbe)**
* *Syntaxe :* `$osv pomme $a homme $a manger $e`
* *Chronologie :* L'objet `pomme` (`@t1`) puis le sujet `homme` (`@t2`) sont posés en attente sur le Tableau Noir (effet de mise en relief et de suspens). Ce n'est qu'à l'arrivée du verbe `manger` (`@t3`) que les deux arcs `subj` et `obj` sont simultanément tracés (`@t3`), avant la fermeture de la boîte (`g1 @t4`).

```mermaid
flowchart TD
    subgraph g1 ["g1 @t4 - Schéma $osv"]
        n3(n3 manger @t3) -->|subj @t3| n2(n2 homme @t2)
        n3 -->|obj @t3| n1(n1 pomme @t1)
    end
```

##### f) Prédicats trivalents (`$svoi`, `$vsoi`, `$osvi`, `$isvo`) et complétude à 4+ participants
> **Énoncé cible :** « Pierre donne un livre à Marie. »

La valence maximale de 3 actants ajoute au Sujet (`s`) et à l'Objet (`o`) un **tiers actant** (`i`, *destinataire / attribution / provenance*) relié par l'arc **`iobj`**. La règle de promotion en position 1 génère exactement 4 constructeurs :

| Variante | Syntaxe Nuudiri | Effet pragmatique et contractions |
| :--- | :--- | :--- |
| **`$svoi`** | `$svoi Pierre $a donner $a livre $a Marie $e` | Ordre canonique neutre (Sujet → Verbe → Objet → Tiers). |
| **`$vsoi`** | `$vsoi donner $a Pierre $a livre $a Marie $e` | **Ordre verbe-initial** ; débloque `$ata` et `$ate` (`$vsoi donner $ata livre $a $you $e`, 7 mots — *« Je te donne un livre. »* ; `$vsoi donner $ata $l1 $a $l2 $e`, 7 mots — *« Je le lui donne. »* ; `$vsoi donner $a $l1 $a $l2 $a $l3 $e`, 9 mots). |
| **`$osvi`** | `$osvi livre $a Pierre $a donner $a Marie $e` | **Focus contrastif sur l'objet** (*« C'est un livre que Pierre donne à Marie »*). |
| **`$isvo`** | `$isvo Marie $a Pierre $a donner $a livre $e` | **Focus contrastif sur le tiers actant** (*« C'est à Marie que Pierre donne un livre »*). |

```mermaid
flowchart TD
    subgraph g1 ["g1 @t5 - Schéma $svoi"]
        v1(v1 donner @t2) -->|subj @t2| n1(n1 Pierre @t1)
        v1 -->|obj @t3| n2(n2 livre @t3)
        v1 -->|iobj @t4| n3(n3 Marie @t4)
    end
```

**Traitement d'un 4e participant par complétude circonstancielle (`$post`) :**
> **Énoncé cible :** « Pierre achète à Marie sa voiture contre 5000 euros. »

Au lieu de créer un schéma à 4 places, le noyau trivalent réifie la transaction (`g1`), et un circonstant `$post` (voir section 2.4.1) branche le 4e participant (`euro 5000`) sur `g1` via le lexème relationnel `contre` :

```text
$svoi Pierre $a acheter $a voiture $a Marie $e
$post contre $a euro 5000 $e
```

```mermaid
flowchart TD
    subgraph g1 ["g1 @t5 - Transaction trivalente"]
        v1(v1 acheter @t2) -->|subj @t2| n1(n1 Pierre @t1)
        v1 -->|obj @t3| n2(n2 voiture @t3)
        v1 -->|iobj @t4| n3(n3 Marie @t4)
    end

    subgraph g2 ["g2 @t7 - Circonstant $post"]
        n4(n4 euro @t6)
        q1[q1 5000 @t6] -->|qual| n4
    end

    g2 -->|contre @t7| g1
```

##### g) Prédicats réfléchis et réciproques transitifs : `$ssvo` et `$msvo` (fusion $s$ et $i$)
Lorsqu'un procès trivalent (`s` = agent, `o` = objet, `i` = bénéficiaire/destinataire) fusionne le sujet et le tiers actant tout en conservant un objet externe, la même loi génère deux classes transitives :

* **Réfléchi transitif (`$ssvo`, `$vsso`, `$ossv` — fusion $s = i$) :**
  > **Énoncé cible :** « Paul s'achète un livre. »
  * *Canonique `$ssvo` :* `$ssvo Paul $a acheter $a livre $e`
  * *Variantes :* `$vsso acheter $a Paul $a livre $e` (focus action) ; `$ossv livre $a Paul $a acheter $e` (focus objet).

* **Réciproque transitif (`$msvo`, `$vmso`, `$omsv` — fusion mutuelle $s \leftrightarrow i$) :**
  > **Énoncé cible :** « Pierre, Paul et Marie s'échangent des livres. »
  * *Canonique `$msvo` :* `$msvo Pierre $a Paul $a Marie $a échanger $a livre $e`
  * *Variantes :* `$vmso échanger $a Pierre $a Paul $a Marie $a livre $e` ; `$omsv livre $a Pierre $a Paul $a Marie $a échanger $e`.
  * *Déterminisme :* malgré le nombre variable $n \ge 2$ de co-sujets, l'analyse reste sans ambiguïté car les rôles `v` (avant-dernier slot) et `o` (dernier slot avant `$e`) ont chacun une place fixe.

```mermaid
flowchart TD
    subgraph g1 ["g1 @t4 - Schéma $ssvo (self + obj)"]
        v1(v1 acheter @t2) -->|self @t2| n1(n1 Paul @t1)
        v1 -->|obj @t3| n2(n2 livre @t3)
    end

    subgraph g2 ["g2 @t6 - Schéma $msvo (selves + obj)"]
        v2(v2 échanger @t4) -->|selves @t4| n3(n3 Pierre @t1)
        v2 -->|selves @t4| n4(n4 Paul @t2)
        v2 -->|selves @t4| n5(n5 Marie @t3)
        v2 -->|obj @t5| n6(n6 livre @t5)
    end
```

##### h) Synthèse sur la polysémie valencielle (`parler`, `laver`, `acheter`)
Grâce à la séparation nette entre le **lexème verbal invariable** et la **topologie des arcs** (`subj`, `obj`, `iobj`, `self`, `selves`), un même verbe couvre sans dérivation morphologique l'ensemble de son spectre actanciel :

| Verbe | Intransitif (`subj`) | Transitif (`subj` + `obj`) | Réfléchi (`self` / `self`+`obj`) | Réciproque (`selves` / `selves`+`obj`) |
| :--- | :--- | :--- | :--- | :--- |
| **`parler`** | `$sv Paul $a parler $e`<br>*« Paul parle. »* | `$svo Paul $a parler $a anglais $e`<br>*« Paul parle anglais. »* | `$ssv Paul $a parler $e`<br>*« Paul se parle. »* | `$msv Paul $a Marie $a parler $e`<br>*« Paul et Marie se parlent. »* |
| **`laver`** | *(usage peu usuel)* | `$svo Paul $a laver $a voiture $e`<br>*« Paul lave la voiture. »* | `$ssv Paul $a laver $e`<br>*« Paul se lave. »* | `$msv Paul $a Marie $a laver $e`<br>*« Paul et Marie se lavent mutuellement. »* |
| **`acheter`** | *(usage peu usuel)* | `$svo Paul $a acheter $a livre $e`<br>*« Paul achète un livre. »* | `$ssvo Paul $a acheter $a livre $e`<br>*« Paul s'achète un livre. »* | `$msvo Paul $a Marie $a acheter $a livre $e`<br>*« Paul et Marie s'achètent des livres. »* |

```mermaid
flowchart TD
    subgraph g1 ["1. $sv (intransitif)"]
        v1(parler) -->|subj| n1(Paul)
    end

    subgraph g2 ["2. $svo (transitif)"]
        v2(parler) -->|subj| n2(Paul)
        v2 -->|obj| n3(anglais)
    end

    subgraph g3 ["3. $ssv (réfléchi)"]
        v3(parler) -->|self| n4(Paul)
    end

    subgraph g4 ["4. $msv (symétrique)"]
        v4(parler) -->|selves| n5(Paul)
        v4 -->|selves| n6(Marie)
    end
```

#### 2.1.2. Les chaînes de qualification (`$x`, `$q`) et leur emboîtement
D'un point de vue logique, chaque qualificatif (épithète ou adverbe chez Tesnière) agit comme un **prédicat unaire** dont l'argument est le nœud qualifié : « petit homme » s'interprète comme $\text{petit}(\text{homme})$, et « très grand » comme $\text{très}(\text{grand})$. Conformément à la règle générale du Tableau Noir (**tout arc va de l'opérateur vers son argument**), chaque qualificatif pointe vers l'élément qu'il modifie via l'arc étiqueté **`qual`** (lu « qualifie »).

##### a) Mécanique des chaînes de qualification autonomes
La syntaxe générale d'une chaîne de qualification est :
`$x <tête> $q <qual_1> <qual_2> ... $q <qual'_1> <qual'_2> ... $e`

Deux règles d'associativité régissent l'interprétation :
* **Juxtaposition (associativité à droite) :** Dans `grand très`, le dernier terme qualifie le précédent (`très` $\xrightarrow{\text{qual}}$ `grand`), lequel qualifie la tête (`grand` $\xrightarrow{\text{qual}}$ `chapeau`).
* **Séparateur `$q` (ramification parallèle) :** Chaque occurrence de `$q` rattache une nouvelle branche indépendante directement au nœud tête (`chapeau`).
* **Attachement direct sur la tête (pas de boîte englobante) :** contrairement aux agrégats exocentriques (`$set`, `$seq`, `$agg`), une chaîne de qualification (construction endocentrique) ne crée aucune boîte conteneur supplémentaire. L'arc actanciel (`subj`, `obj`, `iobj`) et les arcs `qual` pointent directement sur la tête d'actant, ce qui préserve l'unicité du référent dans la pile `($oth, $prv)`.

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

*(Note : dans cette chaîne, la particule `$q` avant `vert` est obligatoire pour éviter que `vert` ne qualifie `très`.)*

```mermaid
flowchart TD
    n1(n1 chapeau)
    q1[q1 grand] -->|qual| n1
    q2[q2 très] -->|qual| q1
    q3[q3 vert] -->|qual| n1
    q4[q4 clair] -->|qual| q3
```

##### b) Emboîtement des chaînes de qualification dans le schéma `$svo`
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
        n1(n1 porter) -->|subj| n2(n2 homme)
        n1 -->|obj| n3(n3 chapeau)

        q1[q1 petit] -->|qual| n2
        q2[q2 grand] -->|qual| n3
        q3[q3 très] -->|qual| q2
        q4[q4 vert] -->|qual| n3
        q5[q5 clair] -->|qual| q4
    end
```

#### 2.1.3. Les agrégats : constructeur paramétré (`$agg`) et chaînage plat (`$set`, `$seq`)
Pour exprimer la multiplicité au sein d'un même rôle syntaxique — par exemple un objet composite (*« des livres, des gâteaux et des fleurs »*), un prédicat composite (*« lisent, résument puis publient »* ou *« s'échangent ou s'achètent »*) ou un groupe d'actants coordonnés — sans multiplier les schémas de valence, le Nuudiri reprend la distinction opérée par Lucien Tesnière entre **connexion** (valence) et **jonction** (coordination).

##### a) Représentation sur le Tableau Noir
Sur le Tableau Noir, tout agrégat est modélisé par un **nœud composite typé** (`agg1`, `agg2`…) d'où partent des arcs orientés et horodatés (`mem @t_k`) vers chacun de ses composants :
* **Polymorphisme complet :** constituant un sommet cible unique sur le Tableau Noir, un nœud agrégat peut occuper indifféremment la place de sujet, objet, tiers, verbe ou circonstant.
* **Rôle de l'horodatage (`@t_k`) :** sur un agrégat non ordonné (`set`, `and`, `or`, `xor`), l'horodatage conserve la trace pragmatique de l'ordre d'énonciation ; sur une séquence (`seq`), il porte en outre la **sémantique de succession temporelle ou logique** entre les membres.

##### b) Deux mécanismes complémentaires de surface
Afin de concilier **économie de mots-clés grammaticaux**, **expressivité logique** et **fluidité linéaire sans parenthèses** (éviter la lourdeur d'une syntaxe « à la Lisp »), le Nuudiri combine deux dispositifs orthogonaux :

1. **Le constructeur général paramétré (`$agg`) :**
   ```text
   $agg <type> $a <item_1> $a <item_2> ... $a <item_n> $e
   ```
   Un unique mot-clé grammatical `$agg` ouvre un nœud agrégat dont le **premier argument est un lexème ordinaire ($\in L$)** précisant le type logique ou structurel (`et`, `ou`, `xor`, `suite`, `hasard`…). Ce mécanisme garde un inventaire ouvert sans consommer de particules grammaticales ($\in P$) et autorise l'emboîtement direct d'agrégats hétérogènes.

2. **Les opérateurs plats haute fréquence (`$set` et `$seq`) :**
   ```text
   <item_1> $set <item_2> ... $set <item_n>
   <item_1> $seq <item_2> ... $seq <item_n>
   ```
   Pour les deux regroupements les plus courants du discours quotidien — sans entrer dans les subtilités booléennes (`or` vs `xor`), prises en charge par `$agg` —, deux particules post-fixes/infixes permettent d'agréger les membres d'un même slot **sans ouvrir de bloc ni ajouter de clôture `$e`** :
   * **`$set`** : collection non ordonnée / cumul simple (*« A et B »*, ensemble ou multi-ensemble sans contrainte d'ordre).
   * **`$seq`** : collection ordonnée / enchaînement (*« A puis B »*, séquence où l'ordre des membres est pertinent).

##### c) Règles d'exécution sur la Machine Virtuelle (sans pile syntaxique)
* **Promotion déterministe sans retour arrière :** lors de la lecture de `<item_1>` dans un slot donné, la Machine Virtuelle crée le nœud `n1`. Si elle rencontre ensuite `$set` ou `$seq` (au lieu de `$a` ou `$e`), elle promouvoit immédiatement `n1` en `mem #1` d'un nœud agrégat `agg1` (`type=set` ou `type=seq`) et y rattache `<item_2>`, `<item_3>`, etc. jusqu'au prochain `$a` ou `$e` du schéma englobant.
* **Règle d'homogénéité (non-mélange) :** une chaîne plate n'utilise qu'**un seul opérateur** (`$set` partout ou `$seq` partout). Pour combiner un ensemble et une séquence (ou une disjonction), on encadre le niveau supérieur avec `$agg` (ex. : `$agg seq $a A $set B $a C $e`).
* **Orthogonalité avec les qualifications et les loci :** chaque membre d'un agrégat peut être qualifié normalement (`livre rouge $q ancien $set vêtement neuf`), et un locus (`$l1`, `$l2` ou `$l3`) placé en fin de chaîne (juste avant `$a` ou `$e`) mémorise l'agrégat complet (`livre $set vêtement $l1`).
* **Règle de portée strictement intra-constituant :** les opérateurs `$agg`, `$set` et `$seq` s'appliquent **uniquement à des mots lexicaux ou à des chaînes de qualification** (actants, verbes, circonstants nominaux) à l'intérieur d'un schéma donné. Ils ne doivent **jamais** être appliqués à des propositions ou phrases complètes (`$v`, `$sv`, `$svo`, etc.), afin d'éviter toute enveloppe récursive externe (de type `$agg xor $a ... $a ... $ee`) qui obligerait l'auditeur à maintenir une parenthèse ouverte sur plusieurs énoncés. Pour relier des propositions entières sous une loi associative, le Nuudiri utilise l'accumulateur sans clôture **`$acc`** (voir section 2.3.3).

##### d) Exemples et graphes résultants

**Exemple 1 — Objet composite non ordonné (`$set`) :**
> **Énoncé cible :** « Pierre achète souvent des livres, des gâteaux et des fleurs. »

```text
$svo Pierre $a acheter souvent $a livre $set gâteau $set fleur $e
```

```mermaid
flowchart TD
    subgraph g1 ["g1 @t6 - Schéma $svo avec agrégat $set"]
        v1(v1 acheter @t2) -->|subj @t2| n1(n1 Pierre @t1)
        q1[souvent @t2] -->|qual| v1
        v1 -->|obj @t3| agg1(["agg1 : set @t4"])
        agg1 -->|mem @t4| n2(n2 livre @t3)
        agg1 -->|mem @t4| n3(n3 gâteau @t4)
        agg1 -->|mem @t5| n4(n4 fleur @t5)
    end
```

**Exemple 2 — Prédicat composite ordonné (`$seq`) :**
> **Énoncé cible :** « Pierre lit, résume puis publie le livre. »

```text
$svo Pierre $a lire $seq résumer $seq publier $a livre $e
```

```mermaid
flowchart TD
    subgraph g1 ["g1 @t6 - Schéma $svo avec prédicat séquentiel $seq"]
        agg1(["agg1 : seq @t3"]) -->|subj @t2| n1(n1 Pierre @t1)
        agg1 -->|obj @t5| n2(n2 livre @t5)
        agg1 -->|"mem #1 @t3"| v1(v1 lire @t2)
        agg1 -->|"mem #2 @t3"| v2(v2 résumer @t3)
        agg1 -->|"mem #3 @t4"| v3(v3 publier @t4)
    end
```

**Exemple 3 — Réciprocité transitive (`$msvo`) et disjonction logique (`$agg xor`) :**
> **Énoncé cible :** « Pierre, Paul et Marie s'échangent ou s'achètent (exclusivement) des livres. »

```text
$msvo Pierre $a Paul $a Marie $a $agg xor $a échanger $a acheter $e $a livre $e
```

```mermaid
flowchart TD
    subgraph g1 ["g1 @t8 - Schéma $msvo avec agrégat paramétré $agg xor"]
        agg1(["agg1 : xor @t4"]) -->|selves @t4| n1(n1 Pierre @t1)
        agg1 -->|selves @t4| n2(n2 Paul @t2)
        agg1 -->|selves @t4| n3(n3 Marie @t3)
        agg1 -->|obj @t7| n4(n4 livre @t7)
        agg1 -->|mem @t5| v1(v1 échanger @t5)
        agg1 -->|mem @t6| v2(v2 acheter @t6)
    end
```

---

### 2.2. Mémoire et coréférence (Navigation sur le Tableau Noir)

#### 2.2.1. Coréférence implicite par pile LIFO (`$oth`, `$prv`)
Par défaut, la réutilisation d'un même lexème comme tête d'actant renvoie à la **dernière instance créée** de ce lexème, sans obliger le locuteur à réserver un locus à l'avance. Cette mémoire implicite repose sur une **pile LIFO globale de profondeur 2 par lexème** (sans retour arrière ni promotion LRU à la lecture, afin d'éviter tout effet de ping-pong en dialogue alterné).

* **Trois formes de surface (strictement préfixes, lecture linéaire gauche-droite) :**
  * **`<tête> [qual...]` (mot nu) :** renvoie le **sommet** de la pile de `<tête>`. Si la pile est vide (première apparition), effectue un **auto-push** implicite (création de la première instance).
  * **`$oth <tête> [qual...]` (*other*) :** crée et empile une **nouvelle instance** au sommet de la pile de `<tête>` (en repoussant l'ancien sommet à la position `$prv`). La mise en cache porte **uniquement sur le lexème tête** (`<tête>`), jamais sur les qualificatifs qui suivent.
  * **`$prv <tête>` (*previous*) :** désigne l'instance située **juste sous le sommet**. Opérateur strictement préfixe prenant **un seul lexème** (sans chaîne de qualification) ; déclenche une **erreur de résolution** si la pile contient moins de 2 éléments.
* **Portée stricte du cache :** la pile `($oth, $prv)` s'applique **uniquement aux têtes d'actants** (arguments non verbaux des slots des 20 constructeurs `$v`–`$isvo`) **et aux têtes lexicales de `$abo`**. Elle exclut les verbes/prédicats, les qualificatifs (`qual`), les ancres permanentes (`$me`, `$you`, `$ctx`), les loci, `$wh` et les boîtes (`$agg`, `$set`, `$seq`, `$ctx`).
* **Perméabilité totale et absence de purge :** les piles sont globales, traversent librement les boîtes `$opn` et `$opnmy` (y compris le discours rapporté) et ne sont jamais remises à zéro. L'horodatage global `@t_k` trace la récence réelle ; si une instance antérieure devient trop éloignée ou est évincée de la profondeur 2, les interlocuteurs la reprécisent via `$lst` ou demandent clarification.
* **Rôle complémentaire de `$lst` et des loci (`$l1`–`$l3`) :** `$oth`/`$prv` gèrent la récence locale de deux instances d'un même lexème ; `$lst` reste nécessaire pour filtrer par qualificatif ou repêcher une instance plus ancienne (et rappeler `$lst $ctx <clé>`), tandis que `$l1`–`$l3` servent à abréger des mots longs (`M3`/`M4`) ou à épingler plus de 2 instances sur la durée.
* **Interaction avec `$fix` (section 2.3.6) :** seule une **création** (`auto-push` ou `$oth`) invalidée par `$fix` marque le sommet de la pile à l'état **`suspect`** (erreur à la lecture). Une simple *lecture* dans une phrase annulée laisse le sommet intact. Un `$oth` ultérieur suit la règle LIFO pure : il empile normalement la nouvelle instance au sommet et fait descendre le sommet `suspect` en position `$prv` (sans écrasement spécial).

> **Énoncé cible :** « Un homme regarde un autre homme. Le premier homme parle. »

```text
$svo homme $a regarder $a $oth homme $e
$sv $prv homme $a parler $e
```

```mermaid
flowchart TD
    subgraph g1 ["g1 @t1 - $svo homme $a regarder $a $oth homme $e"]
        v1(v1 regarder @t1) -->|subj @t1| n1(n1 homme @t1)
        v1 -->|obj @t1| n2(n2 homme @t1)
    end
    subgraph stack ["Pile LIFO de homme @t1"]
        s0["sommet : n2"]
        s1["$prv : n1"]
    end
    subgraph g2 ["g2 @t2 - $sv $prv homme $a parler $e"]
        v2(v2 parler @t2)
    end
    v2 -.->|subj coref @t2| n1
```

#### 2.2.2. La coréférence par recherche récente (`$lst`)
Le constructeur **`$lst`** (*last*) permet de désigner un nœud déjà présent sur le Tableau Noir en exploitant l'horodatage pragmatique (`@t_k`), notamment lorsqu'une recherche porte au-delà de la profondeur 2 du cache LIFO ou nécessite un filtrage par qualificatifs.

* **Dualité avec `$x` :** `$lst` suit exactement la même syntaxe qu'une chaîne de qualification `$x` (avec la même règle d'élision du premier `$q`, et du `$e` final lorsqu'il est borné par un `$a` ou un `$e` englobant) :
  ```text
  $lst <tête> [$q <qual_1> ... ] [$e]
  ```
* **Filtrage vs Construction :** contrairement à `$x` qui *crée* de nouveaux nœuds et arcs `qual`, `$lst` *filtre* l'existant. La Machine Virtuelle remonte la ligne d'horodatage `@t_k` en arrière (en ignorant tout élément marqué `slip`) et retourne le nœud le plus récent portant `<tête>` et vérifiant l'ensemble des qualifications demandées.

> **Énoncé cible :** « Un grand homme mange une pomme. Un petit homme mange une poire. Le grand homme regarde la pomme. »

* *À $t_1$ :* `$svo homme grand $a manger $a pomme $e` → crée `g1 @t1` avec `n1: homme` (qualifié par `grand`), `v1: manger`, `n2: pomme`.
* *À $t_2$ :* `$svo $oth homme petit $a manger $a poire $e` → crée `g2 @t2` avec `n3: homme` (nouvelle instance qualifiée par `petit`), `v2: manger`, `n4: poire`.
* *À $t_3$ :* `$svo $lst homme grand $a regarder $a pomme $e` → crée `g3 @t3` avec `v3: regarder`. Pour le sujet, `$lst homme grand` remonte le temps, ignore `n3` (qui est `petit`) et pointe sur `n1` (ici équivalent à `$prv homme`). Pour l'objet, `pomme` nu pointe directement sur `n2` via le cache LIFO.

```mermaid
flowchart TD
    subgraph g1 [g1 @t1]
        v1(v1 manger @t1) -->|subj| n1(n1 homme @t1)
        v1 -->|obj| n2(n2 pomme @t1)
        q1[grand @t1] -->|qual| n1
    end
    subgraph g2 [g2 @t2]
        v2(v2 manger @t2) -->|subj| n3(n3 homme @t2)
        v2 -->|obj| n4(n4 poire @t2)
        q2[petit @t2] -->|qual| n3
    end
    subgraph g3 [g3 @t3]
        v3(v3 regarder @t3)
    end

    v3 -.->|subj coref @t3| n1
    v3 -.->|obj coref @t3| n2
```

##### Rappel d'une boîte de contexte fermée (`$lst $ctx <clé>`)
Sans ajouter de nouvelle particule à $P$ ni maintenir de table associative de registres, `$lst` reconnaît un second mode lorsqu'il est immédiatement suivi de **`$ctx`** ($\in P$) :

```text
$lst $ctx <clé>
```

* **Syntagme auto-clos et sans collision :** la Machine Virtuelle lit exactement **un seul lexème `<clé>`** ($\in L$, sans qualification `$q` ni clôture `$e` propre) et remonte l'horodatage `@t_k` pour pointer vers la **dernière boîte `$opn <clé> ... $cls <clé>` ou `$opnmy <clé> ... $cls <clé>` refermée et non marquée `slip`**. Cette forme évite toute collision entre l'étiquette d'une scène (`$lst $ctx rêve`) et un éventuel nom commun identique prononcé à l'intérieur (`$lst rêve`).
* **Épinglage optionnel dans un locus :** comme tout rappel, `$lst $ctx <clé>` peut être épinglé dans un locus en fin de slot si la scène doit être citée plusieurs fois (ex. `$abo $lst $ctx rêve $l1`, ou `$svo $me $a aimer $a $lst $ctx rêve $l1 $e`).

#### 2.2.3. Les loci référentiels (`$l1`, `$l2`, `$l3`), la clôture mémorisante (`$esto`) et la cataphore (`$new`)
Pour éviter d'inventer, de retenir et de gérer un espace ouvert de variables nommées (modèle trop proche des langages formels ou juridiques à l'oral), le Nuudiri s'inspire librement des **loci spatiaux des langues signées** (LSF, ASL) : au lieu d'une table associative infinie, la Machine Virtuelle dispose de **trois emplacements mobiles fermés** — **`$l1`**, **`$l2`**, **`$l3`** (métaphoriquement gauche / droite / loin) — complétant les ancres déictiques (`$me`, `$you`, `$ctx`), l'ancre thématique centrale (`$t`) et le cache LIFO `($oth, $prv)`.

> **Articulation avec `($oth, $prv)` :** les loci ne sont plus obligatoires pour les reprises courtes d'un même lexème. Ils se spécialisent dans l'**épinglage longue durée** (notamment au-delà de 2 instances actives d'un même lexème), le suivi de **propositions réifiées** (`$esto $l1`) et l'**économie vocale** pour éviter de répéter des lexèmes longs (`M3`/`M4`).

> **Note terminologique :** dans une langue orale et écrite, le terme *locus* (emprunté par analogie aux *loci* spatiaux des langues signées) désigne un emplacement **mental et discursif**, non un point physique en trois dimensions. La perte de la simultanéité visuelle oblige précisément à compenser par une syntaxe positionnelle explicite (lecture en début de slot, écriture en fin de slot). Ce terme relève du formalisme interne de conception ; une grammaire pédagogique pourra simplement parler de *repères* (par exemple associés à une image *gauche / droite / loin* ou *ici / là / là-bas*).

* **Charge cognitive alignée sur la mémoire de travail :** les langues signées maintiennent rarement plus de 2 à 4 loci actifs en parallèle dans l'espace de signation. Combinés à `$t`, les trois loci couvrent jusqu'à **4 référents tiers suivis simultanément** — actants concrets, agrégats, concepts abstraits, situations opposées ou propositions réifiées — puis se recyclent naturellement d'une scène à l'autre.
* **Anaphore positionnelle sur `$l1`, `$l2`, `$l3` (lecture vs écriture sans pile syntaxique) :** dans un slot ouvert (argument de `$v`–`$isvo`, tête de `$x`, membre de `$agg`/`$set`/`$seq`, thème `$abo`, en-tête de `$opnmy`, valeur de `$ans`, argument de la triade binaire), la disjonction $W = P \sqcup L$ rend le rôle du locus déterministe selon l'état du slot :
  * **En début de slot (slot vide) — lecture :** `$l_i` rappelle la cible actuellement enregistrée dans le locus *i* et trace un arc `coref` figé à `@t_k` vers ce sommet (ex. `$svo $l1 $a aimer $a $l2 $e`). Il peut être qualifié normalement (`$l1 fatigué`).
  * **En fin de slot (slot non vide) — écriture :** `$l_i` mémorise la **racine du slot courant** (nœud tête, agrégat `agg1` en fin de chaîne `$set`/`$seq`, ou boîte rappelée par `$lst $ctx <clé>`). Il **clôt les qualificatifs du slot** (aucun qualificatif ne peut le suivre dans ce slot : il est immédiatement suivi de `$a`, `$e` ou de la fin de `$abo`/`$opnmy`) et **un seul locus d'écriture** est admis par slot (`homme $l1 $l2` est interdit).
  * **Lecture suivie d'écriture (copie ou transfert) :** `$abo $l1 $l2` lit `$l1`, le promeut en `$t` et le copie dans `$l2` ; `$l1 fatigué $l2` rappelle `$l1`, lui pose une qualification épisodique et copie le nœud tête dans `$l2` ; `$vso manger $at $l1 $a pomme $e` copie `$t` dans `$l1` (alors que `$vso manger $ata $l1 $e` ferme le slot de `$t` et *lit* `$l1` comme objet).
  * **Réaffectation / écrasement :** écrire une nouvelle cible dans `$l_i` écrase son contenu précédent ; les arcs `coref` déjà tracés à des instants antérieurs restent figés sur l'ancien sommet.
* **Hors slot (boîtes prédicatives) — primitive obligatoire `$esto $l_i` :** juste après un `$e`, un locus nu ouvrirait un syntagme autonome (ex. `$l1 fatigué`). Pour clore une boîte prédicative (`$v`–`$isvo`) **et** l'enregistrer dans un locus, le Nuudiri impose la primitive **`$esto`** suivie d'un locus (`$sv chien $a voler $esto $l1`). *(Les boîtes multi-phrases `$opn`/`$opnmy ... $cls <clé>` ne passent ni par `$esto` ni par une table associative : elles se rappellent par `$lst $ctx <clé>`, section 2.2.2.)*
* **Cataphore par promesse de locus (`$new $l_i`) :**
  * **`$new $l_i`** réserve immédiatement le locus *i* (strictement `$l1`, `$l2` ou `$l3` — jamais un lexème `<clé>` ni `$ctx <clé>`) sous forme de *promesse en attente* rattachée au slot courant, écrasant toute affectation antérieure sur `$l_i`.
  * **Résolution et bonne formation :** la promesse est résolue dès le prochain **`<arg> $l_i`** en fin de slot ou le prochain **`$esto $l_i`**, qui branche l'arc pendant sur la cible nouvellement créée et actualise `$l_i` pour de futures lectures. Un énoncé n'est bien formé que si toutes les promesses `$new $l_i` sont résolues avant la clôture de leur contexte ou la fin du discours.

**Exemple 1 — Actants concrets (`$l1`, `$l2`) :**
> **Énoncé cible :** « Un homme mange une pomme rouge. Il l'aime beaucoup. »

```text
$svo homme $l1 $a manger $a pomme rouge $l2 $e
$svo $l1 $a aimer beaucoup $a $l2 $e
```

* *Économie :* **18 mots** sans aucune clé lexicale (et **15 mots** en combinant avec `$abo` / `$t` : `$abo homme` + `$vso manger $ata pomme rouge $l1 $e` + `$vso aimer beaucoup $ata $l1 $e`, contre **22 mots** dans l'ancienne version à clés nommées).

```mermaid
flowchart TD
    subgraph loci [Loci @t1]
        r1["l1 : n1"]
        r2["l2 : n2"]
    end
    subgraph g1 [g1 @t1]
        v1(v1 manger @t1) -->|subj| n1(n1 homme @t1)
        v1 -->|obj| n2(n2 pomme @t1)
        q1[rouge @t1] -->|qual| n2
    end
    subgraph g2 [g2 @t2]
        v2(v2 aimer @t2)
        q2[beaucoup @t2] -->|qual| v2
    end

    v2 -.->|subj coref @t2| n1
    v2 -.->|obj coref @t2| n2
```

**Exemple 2 — Opposition de situations abstraites (`$esto $l1`, `$esto $l2`) :**
> **Énoncé cible :** « D'un côté il pleut, de l'autre il neige ; je préfère qu'il pleuve. »

```text
$v pleuvoir $esto $l1
$v neiger $esto $l2
$svo $me $a préférer $a $l1 $e
```

*(**15 mots**, sans ouvrir ni fermer de contexte nommé `$opn`/`$cls` : les loci accueillent directement des propositions uniques au même titre que des entités concrètes, à l'image des *discourse loci* des langues signées.)*

#### 2.2.4. Clôture mémorisante (`$esto`) et contractions syntaxiques (4 macros de surface)
Avec l'abandon de `$sto` et `$rcl`, l'ancien sucre syntaxique `$esto` devient une **primitive obligatoire** (un délimiteur jumelé à `$e`, consommable en une seule particule de $P$) :

```text
$esto <locus>    (où <locus> ∈ {$l1, $l2, $l3})
```

Elle ferme la boîte prédicative courante (`$v`–`$isvo`) et mémorise **la boîte entière** dans `<locus>` (ou résout une promesse `$new <locus>`).

L'inventaire des contractions syntaxiques (sucre décomposable mécaniquement en primitives de $P$) se réduit alors à **quatre macros** :

| Contraction | Décomposition | Portée et effet sur le Tableau Noir | Exemple |
| :--- | :--- | :--- | :--- |
| **`$at`** | `$a` + `$t` | Introduit l'ancre thématique `$t` **ouverte** en argument médian (obligatoire si `$t` est qualifié, agrégé ou copié dans un locus). | `$vso manger $at affamé $a pomme $e`<br>`$vso manger $at $l1 $a pomme $e` |
| **`$ata`** | `$a` + `$t` + `$a` | Introduit l'ancre thématique `$t` **nue** en argument médian et passe immédiatement à l'argument suivant (compatible avec un locus en lecture ou une promesse : `$ata $l1`, `$ata $new $l1`). | `$vso manger $ata pomme $e`<br>`$vsoi donner $ata $l1 $a $l2 $e` |
| **`$ate`** | `$a` + `$t` + `$e` | Introduit l'ancre thématique `$t` **nue** en dernier argument et ferme le bloc courant. | `$vs parler $ate`<br>`$svo Pierre $a cueillir $ate` |
| **`$ee`** | `$e` + `$e` | Ferme simultanément une boîte interne (`$svo`, `$x`, `$agg`, ou un `$post`/`$ins` unaire explicite) et la boîte englobante (`$pre`, `$post`, `$ins`, `$svo`). | `$pre temps $a $sv $me $a être-enfant $ee`<br>`$pre cause $a $v pleuvoir $e $post probable $ee` |

> **Absence de contraction triple (`$eee`) :** l'inventaire des contractions s'arrête à la double clôture `$ee`. Lorsque trois clôtures `$e` se succèdent théoriquement en fin de chaîne (par exemple une chaîne explicite `$x ... $e` fermant le dernier argument d'une proposition elle-même enchâssée dans un circonstant binaire `$pre`/`$post`/`$ins`), l'énoncé s'écrit **`$ee $e`** (ex. : `$pre temps $a $svo $me $a voir $a $x cerf grand $ee $e`), sauf si l'une des clôtures internes est facultative et élidée.

> **Portée de `$esto $l_i` en présence de `$post` :** `$esto $l_i` ferme et mémorise toujours le noyau prédicatif nu (`$v`–`$isvo`) **avant** d'éventuels circonstants ou modificateurs postposés (`$v pleuvoir $esto $l1 $post probable $e`). Le locus `$l1` désigne strictement cette boîte prédicative de base (`$v pleuvoir $e`), tandis que les `$post` ultérieurs s'y rattachent de l'extérieur sans modifier le référent enregistré. En revanche, `$esto` ne peut jamais remplacer le `$e` final d'un `$post` ou `$ins` unaire.

> **Contrainte phonétique :** lors de l'assignation des formes orales aux mots-clés grammaticaux, les réalisations des loci très fréquents **`$l1`**, **`$l2`**, **`$l3`**, de la primitive **`$esto`**, des opérateurs **`$oth`**, **`$prv`**, **`$fix`** et de la triade **`$at`**, **`$ata`**, **`$ate`** devront être nettement distinctes entre elles et séparées de `$a`, `$t` et `$e` afin d'éviter toute confusion à l'écoute.

#### Synergie entre variantes prédicatives (`$vso`, `$osv`) et contractions sur `$t`
Sans `$arcl` ni `$arcle`, les variantes `$vso` et `$osv` conservent la même longueur que `$svo` lorsqu'elles rappellent un locus (7 mots dans les trois cas pour `$svo $l1 $a manger $a pomme $e`, `$vso manger $a $l1 $a pomme $e` et `$osv pomme $a $l1 $a manger $e`) : leur rôle y est purement pragmatique (focus). En revanche, dès que le sujet correspond au **thème actif `$t`**, basculer en `$vs`/`$vso`/`$vsoi` le repousse derrière `$a` et débloque `$ata` ou `$ate` :

* **Thème actif `$t` en sujet :** `$vso manger $ata pomme $e` tient en **5 mots** au lieu de **7** pour `$svo $t $a manger $a pomme $e`.
* **Thème actif `$t` en objet :** la forme canonique `$svo` le place déjà en finale et profite directement de `$ate` (`$svo Pierre $a cueillir $ate`, **5 mots** contre **7** pour `$osv $t $a Pierre $a cueillir $e`).

---

### 2.3. Pragmatique et macro-structuration

#### 2.3.1. La thématisation pragmatique (`$abo`) et l'ancre thématique (`$t`)
Le constructeur **`$abo`** (*about*) remplit une double fonction **pragmatique et référentielle** : il place un unique élément au premier plan sur le Tableau Noir (entité, ancre déictique, agrégat, boîte réifiée rappelée ou noyau prédicatif qualifié) et le désigne comme nouvelle valeur de l'ancre thématique globale **`$t`** (ainsi que d'`abo_actif`, cible de `$z`). Lorsque son thème est une tête lexicale ($\in L$, éventuellement préfixée par `$oth` ou `$prv`), celle-ci participe pleinement au cache LIFO global (section 2.2.1).

* **Syntaxe strictement mono-thème et élision de `$e` :**
  ```text
  $abo <thème unique> [$e]
  ```
  Contrairement aux versions antérieures multi-thèmes, `$abo` n'admet ni séparateur `$a` ni liste de pivots : pour installer plusieurs référents nommés, on enchaîne soit des `$abo` successifs (avec locus d'écriture interne au besoin), soit des écritures de loci (`$l1`–`$l3`) directement en ligne dans les prédications. Alignée sur le régime unaire de la triade (section 2.4.2) et l'en-tête d'`$opnmy` (section 2.3.2), la clôture `$e` d'`$abo` est :
  * **élidable** devant toute particule de $P$ exclue d'`$abo` (`$v`–`$isvo`, `$z`, `$t`, `$at`, `$ata`, `$ate`, `$abo`, `$ans`, `$acc`, `$opn`, `$opnmy`, `$cls`, `$pre`, `$post`, `$ins`, `$fix`) ainsi qu'en fin de tour de parole ;
  * **obligatoire** devant un lexème nu ($\in L$, ex. `$abo $you Pierre $e homme petit`) **et devant un locus `$l1`–`$l3` ouvrant une nouvelle phrase autonome** (ex. `$abo homme $e $l1 fatigué`), car un locus immédiatement placé après le thème d'`$abo` est interprété comme une écriture dans ce locus (`$abo homme $l1`) ;
  * indépendante des clôtures internes : tout sous-bloc explicite ouvert à l'intérieur d'`$abo` (`$x ... $e`, `$agg ... $e`, `$lst ... $e`) conserve sa propre clôture avant l'élision éventuelle du `$e` d'`$abo` (ex. `$abo $x Pierre $e $z attention`).
* **Contenu autorisé et frontière structurelle :**
  * *Autorisé (un unique constituant tête, éventuellement qualifié) :* un lexème ($\in L$, nu ou préfixé par `$oth`/`$prv`), une chaîne de qualification (`$x ... $e` ou forme abrégée), une ancre permanente (`$me`, `$you`, `$ctx`), un locus en lecture (`$l1`, `$l2`, `$l3`), un pointeur de recherche arrière (`$lst <...>` ou `$lst $ctx <clé>`), un agrégat intra-constituant (`$agg`, `$set`, `$seq` pour thématiser un groupe comme un unique nœud racine, ex. `$abo Pierre $set Marie`), ainsi qu'un **unique locus en écriture** (`$l1`, `$l2` ou `$l3`) en fin de thème pour sauvegarder celui-ci avant qu'un futur `$abo` ne l'écrase (ex. `$abo homme $l1` ou `$abo $l1 $l2`).
  * *Exclu :* `$t` et ses contractions (`$at`, `$ata`, `$ate`, pour éviter toute confusion entre ancien et nouveau thème et bloquer `$abo $t`), `$wh`, `$new`, `$a` (hors sous-bloc `$agg` explicite), `$esto` sur la boîte `$abo` elle-même, un second locus d'écriture (`$abo homme $l1 $l2`), tout schéma prédicatif (`$v`–`$isvo`), acte formulaire (`$z`), boîte de contexte (`$opn`/`$opnmy`/`$cls`), accumulateur (`$acc`), bloc de réponse (`$ans`), élément de la triade (`$pre`/`$post`/`$ins`), ou autre bloc `$abo`.
* **Cycle de vie global et absence de pile syntaxique :**
  1. **Démarrage ($t_0$) :** `$t = $me` et `abo_actif = $ctx`.
  2. **Sur `$abo <X> [$e]` (et uniquement là, hors réinitialisation de contexte énonciatif) :** `$t` et `abo_actif` basculent tous deux vers le **nœud racine `r_k`** du thème `abo_k`, écrasant leurs valeurs précédentes.
  3. **Persistance globale et portée sous `$opnmy` :** aucune autre construction (`$pre`, `$post`, `$ins`, `$opn`, `$acc`, `$ans`, `$z`, prédications `$v`–`$isvo`, lectures ou écritures des loci `$l1`–`$l3`) ne réinitialise ni ne restaure `$t` ou `abo_actif`. **Seule exception :** l'ouverture d'un contexte avec prise de rôle (`$opnmy`, section 2.3.2) réinitialise localement `$t` à `me_k` et `abo_actif` à `ctx_k` comme au début d'un discours, puis restaure les valeurs parentes à `$cls <clé>`.
  4. **Effet post-`$abo` sur `$z` :** dès le premier `$abo` d'un même cadre énonciatif, les deux pointeurs coïncident définitivement. Revenir à `$me` via `$abo $me` fait donc aussi pointer les arcs `about` des `$z` suivants vers `$me` (et non plus vers `$ctx` comme à $t_0$) ; pour replacer `abo_actif` sur la situation d'énonciation, il faut passer par `$abo $ctx` (qui place également `$t = $ctx`).
  5. **Interaction avec `($oth, $prv)` et `$fix` :** lorsqu'un `$abo` porte sur une tête lexicale ($\in L$, hors ancres permanentes, loci et agrégats), cette tête alimente également la pile LIFO `($oth, $prv)` (section 2.2.1). Si un `$abo` est annulé par `$fix` (section 2.3.6), `$t` et `abo_actif` passent à l'état `suspect` jusqu'au prochain `$abo` explicite (et le sommet de la pile est marqué `suspect` uniquement si cet `$abo` avait *créé* l'instance).
* **Vocatif et absence de « pioche » lexicale par `$z` :** le Nuudiri n'introduit aucune particule `$voc` dédiée. L'interpellation s'exprime par **`$abo $you <nom>`** (ex. `$abo $you Pierre $z bonjour`, 5 mots). `$abo` n'alimente aucun rôle argumental caché dans `$z` : `$abo pomme $z donner` reste une simple juxtaposition pragmatique, et les injonctions productives avec actant relèvent des schémas verbaux réguliers (`$osv pomme $a $you $a donner $e`, 7 mots, ou précédés de `$pre ordre`).

##### a) Chaîne thématique anonyme et retour explicite à `$me`
> **Énoncé cible :** « Un homme mange une pomme, puis il caresse un chien. Quant à moi, je pars. »

```text
$abo homme
$vso manger $ata pomme $e
$vso caresser $ata chien $e
$abo $me
$vs partir $ate
```

* **Économie et contraste avec les loci :** les deux prédications autour d'`homme` tiennent en **12 mots** sans immobiliser de locus (contre **15 mots** en ligne avec `$l1` : `$svo homme $l1 $a manger $a pomme $e $vso caresser $a $l1 $a chien $e`).

```mermaid
flowchart TD
    subgraph abo1 ["abo1 @t1 - $abo homme"]
        n1(n1 homme @t1)
    end

    subgraph g1 ["g1 @t2 - $vso manger $ata pomme $e"]
        v1(v1 manger @t2) -->|obj @t2| n2(n2 pomme @t2)
    end

    subgraph g2 ["g2 @t3 - $vso caresser $ata chien $e"]
        v2(v2 caresser @t3) -->|obj @t3| n3(n3 chien @t3)
    end

    subgraph abo2 ["abo2 @t4 - $abo $me"]
        m1([$me])
    end

    subgraph g3 ["g3 @t5 - $vs partir $ate"]
        v3(v3 partir @t5)
    end

    v1 -.->|"subj coref ($t) @t2"| n1
    v2 -.->|"subj coref ($t) @t3"| n1
    v3 -.->|"subj coref ($t) @t5"| m1
```

##### b) Factorisation d'un verbe doublement qualifié
> **Énoncé cible :** « S'agissant d'observer très attentivement et de nuit : un homme observait ainsi un cerf ; quant à la forêt, moi aussi je l'observais ainsi. »

```text
$abo observer attentivement très $q nuit
$svo homme $ata cerf $e
$osv forêt $a $me $ate
```

* **Pragmatique et économie :** `$abo` met en relief la manière (`attentivement très`) et le cadre (`$q nuit`) du procès avant d'énoncer les protagonistes. Le nœud `n1 (observer)` et ses deux branches `qual` sont ensuite rappelés sans clé via `$ata` (dans `$svo`) puis `$ate` (dans `$osv`), ramenant l'ensemble à **16 mots** (contre **22 mots** en répétant le syntagme verbal — soit environ 27 % d'économie — et **21 mots** contre **33 mots** dès une troisième prédication comme `$svo Marie $ata cerf $e`).

```mermaid
flowchart TD
    subgraph abo1 ["abo1 @t1 : Thème verbal"]
        n1(n1 observer @t1)
        q1[attentivement @t1] -->|qual| n1
        q2[très @t1] -->|qual| q1
        q3[nuit @t1] -->|qual| n1
    end

    subgraph g1 ["g1 @t2 : $svo homme $ata cerf $e"]
        n2(n2 homme @t2)
        n3(n3 cerf @t2)
    end

    subgraph g2 ["g2 @t3 : $osv forêt $a $me $ate"]
        n4(n4 forêt @t3)
        m1([$me])
    end

    n1 -.->|"subj coref @t2"| n2
    n1 -.->|"obj coref @t2"| n3
    n1 -.->|"obj coref @t3"| n4
    n1 -.->|"subj coref @t3"| m1
```

##### c) Vocatif et enchaînement d'actes formulaires (`$abo $you <nom>` + `$z`)
> **Énoncé cible :** « Pierre, bonjour ! Merci ! »

```text
$abo $you Pierre
$z bonjour
$z merci
```

* **Lecture sur le Tableau Noir :** `$abo $you Pierre` pose la qualification épisodique `Pierre` sur l'ancre permanente `$you` et aligne `$t` et `abo_actif` sur ce sommet (`@t1`). Les deux actes `$z` tracent chacun un arc pragmatique **`about`** figé à leur instant d'énonciation vers `$you`, en **7 mots** sans répéter l'apostrophe (et **5 mots** pour une formule isolée `$abo $you Pierre $z bonjour`). *(À l'inverse, un `$z bonjour` prononcé à froid sans `$abo` préalable trace `about` vers `$ctx`, tandis que $E_{\text{sem}}$ et $E_{\text{corp}}$ relient l'acte à l'allocutaire réel.)*

```mermaid
flowchart TD
    subgraph abo1 ["abo1 @t1 - $abo $you Pierre"]
        q1["q1 Pierre @t1"] -->|qual @t1| you1([$you])
    end

    subgraph g1 ["g1 @t2 - $z bonjour"]
        n1(n1 bonjour @t2)
    end

    subgraph g2 ["g2 @t3 - $z merci"]
        n2(n2 merci @t3)
    end

    g1 -->|about @t2| you1
    g2 -->|about @t3| you1
```

#### 2.3.2. Les boîtes de contexte nommées (`$opn`, `$opnmy`, `$cls`)
Pour regrouper un ensemble d'énoncés au sein d'une même unité discursive (une scène, un épisode, un récit, une hypothèse ou une citation) sans recourir à des parenthèses anonymes difficiles à suivre à l'oral, le Nuudiri introduit une famille de macro-délimiteurs : deux constructeurs d'ouverture (**`$opn`** et **`$opnmy`**) et un destructeur unique (**`$cls`**).

* **Clé sémantique obligatoire :** contrairement à la micro-clôture anonyme `$e` (qui ferme les schémas locaux `$svo`, `$x`, `$pre`, `$post`), `$opn`, `$opnmy` et `$cls` prennent obligatoirement en argument une **clé lexicale en un seul mot** ($\in L$) porteuse de sens (ex. : `enfance`, `rêve`, `récit`, `parole`).
* **Deux constructeurs pour le même objet boîte `ctx_k` :**

| Constructeur | Signature | Portée sur la VM à l'ouverture | Effet de `$cls <clé>` |
| :--- | :--- | :--- | :--- |
| **`$opn`** *(cadre événementiel)* | `$opn <clé> ... $cls <clé>` | Crée `ctx_k` et son ancre locale `$ctx` ; **hérite** de `$me`, `$you`, `$t` et `abo_actif` du parent. | Referme `ctx_k` et restaure `$ctx` du parent. |
| **`$opnmy`** *(cadre énonciatif / prise de rôle)* | `$opnmy <clé> <loc> [$a <all>] [$e] ... $cls <clé>` | Crée `ctx_k`, `me_k` (lié à `<loc>`) et `you_k` (lié à `<all>`, ou ancre fraîche anonyme si absent) ; réinitialise **`$t ← me_k`** et **`abo_actif ← ctx_k`**. | Referme `ctx_k` et **restaure automatiquement** `($me, $you, $ctx, $t, abo_actif)` du cadre parent. |

* **Prise de rôle (*role shift*) avec `$opnmy` :** inspiré du transfert personnel / *role shift* des langues signées (LSF, ASL), `$opnmy` (*open me-you*) modélise une citation directe ou une pensée rapportée comme un micro-discours autonome :
  * **Évaluation préalable de l'en-tête :** `<loc>` et `<all>` sont évalués dans le **cadre parent** avant la bascule des ancres, ce qui autorise aussi bien l'inversion directe (`$opnmy r2 $you $a $me`) que la création et l'épinglage de loci à la volée (`$opnmy parole Pierre $l1 $a Marie $l2`).
  * **Bascule sur le Tableau Noir :** `me_k` et `you_k` sont deux nœuds locaux distincts reliés par des arcs **`spk`** et **`addr`** figés à `@t_i` vers `<loc>` et `<all>`. Si `<all>` est omis, `you_k` demeure une ancre locale anonyme libre (complétable par $E_{\text{sem}}$ / $E_{\text{corp}}$).
  * **Loi d'élision du `$e` d'en-tête (identique à `$abo` et à la triade unaire) :** après `<clé>` (toujours 1 lexème $\in L$), le premier slot `<loc>` s'ouvre sans `$a`. La clôture `$e` finale d'en-tête est **élidable** devant toute particule de $P$ exclue du slot (`$v`–`$isvo`, `$z`, `$t`, `$at`, `$ata`, `$ate`, `$abo`, `$ans`, `$acc`, `$opn`, `$opnmy`, `$cls`, `$pre`, `$post`, `$ins`, `$fix`) et **obligatoire** uniquement devant un lexème nu ($\in L$) ou un locus autonome (`$l1`–`$l3`) ouvrant le corps.
  * **Perméabilité des loci et du cache LIFO :** `$l1`, `$l2`, `$l3` ainsi que les piles `($oth, $prv)` restent globaux et traversent librement les boîtes `$opn` et `$opnmy`.
* **Rappel à la volée par `$lst $ctx <clé>` (sans table de registres) :** aucune table associative ni aucune promesse `$new $ctx <clé>` ne sont maintenues pour les boîtes de contexte. Dès que `$cls <clé>` referme la boîte `ctx_k`, celle-ci reste simplement tracée dans l'historique horodaté du Tableau Noir et peut être rappelée ultérieurement via **`$lst $ctx <clé>`** (section 2.2.2), puis éventuellement épinglée dans un locus.
* **Emboîtement maîtrisé :** les contextes peuvent s'emboîter (une boîte de contexte peut en contenir une autre, y compris une citation dans une citation), bien que la profondeur d'emboîtement soit encouragée à rester faible pour préserver la lisibilité cognitive. L'usage de clés sémantiques évite de compter les niveaux : le locuteur associe naturellement chaque `$cls <clé>` au `$opn` ou `$opnmy <clé>` correspondant.
* **Caractère optionnel :** pour des prédications simples et autonomes, l'encadrement `$opn ... $cls` n'est pas nécessaire.

> **Énoncé cible (`$opn` simple) :** « [Début journée] J'ai mangé une pomme. [Début rêve] Un chien volait. [Fin rêve] [Fin journée] J'aime ce rêve. »

* *Ouverture de `journée` :* `$opn journée`
* *Prédication 1 :* `$svo $me $a manger $a pomme $e`
* *Contexte emboîté `rêve` :* `$opn rêve $sv chien $a voler $e $cls rêve` → ferme `rêve`.
* *Fermeture de `journée` :* `$cls journée` → ferme `journée`.
* *Reprise ultérieure :* `$svo $me $a aimer $a $lst $ctx rêve $e` → remonte l'historique jusqu'à la boîte `rêve` refermée.

```mermaid
flowchart TD
    subgraph ctx_j [ctx_j : journée]
        subgraph g1 [g1]
            v1(manger) -->|subj| m1([$me])
            v1 -->|obj| n1(pomme)
        end

        subgraph ctx_r [ctx_r : rêve]
            subgraph g2 [g2]
                v2(voler) -->|subj| n2(chien)
            end
        end
    end

    subgraph g3 [g3]
        v3(aimer) -->|subj| m2([$me])
    end

    v3 -.->|obj coref| ctx_r
```

#### 2.3.3. L'accumulation de propositions (`$acc`) : agrégation sans parenthèses
Pour coordonner ou opposer des **propositions entières** (*« Soit il pleut, soit il neige »*, *« Ou bien Pierre vient, ou bien Marie écrit »*, *« D'une part… d'autre part… »*) sans recourir à un constructeur enveloppant qui exigerait une clôture globale en fin de séquence, le Nuudiri introduit l'accumulateur préfixe **`$acc`** (*accumulate*).

* **Syntaxe linéaire :**
  ```text
  $acc <op> <proposition_1>
  $acc <op> <proposition_2>
  [... $acc <op> <proposition_n>]
  ```
  L'opérateur `<op>` est un **unique mot lexical ($\in L$)** précisant la loi d'agrégation (`xor`, `ou`, `et`, `suite`, `alternative`…).
* **Exécution sur la Machine Virtuelle (pliage gauche-droite sans pile syntaxique) :**
  1. À la lecture de `$acc <op>`, la Machine Virtuelle ouvre un nœud agrégat `agg1 (type=<op>)` dans un registre d'accumulation courant, analyse normalement la boîte suivante (`g1`, prédicative ou acte formulaire `$z`) et la rattache comme `mem #1`. L'accumulation ne modifie ni `$t`, ni `abo_actif`, ni les loci `$l1`–`$l3` (hors écriture explicite interne à une clause).
  2. Si l'énoncé immédiatement suivant commence à nouveau par `$acc` avec le **même** `<op>`, la Machine Virtuelle rattache la boîte `g2` comme `mem #2` de `agg1`, et ainsi de suite (loi associative d'un monoïde).
  3. Dès qu'une phrase suivante ne commence pas par `$acc <op>` (ou change d'opérateur, ou rencontre soit `$cls`, soit la clôture `$e` d'un bloc englobant `$pre`/`$post`/`$ins`), le registre d'accumulation se referme automatiquement et livre le nœud `agg1`, **sans aucune particule de clôture globale**.
  4. **Réparation par `$fix` (section 2.3.6) :** tant que l'accumulation est ouverte, `$fix` invalide rétroactivement **toute** la construction `$acc <op>` en cours (étiquette `slip @t_m`) et libère immédiatement l'accumulateur ainsi que son `<op>` associé, permettant de redémarrer une nouvelle chaîne `$acc <op>` (y compris juste après `$fix`). Une fois l'accumulation implicitement refermée par un énoncé ordinaire, `$fix` ne cible plus que ce nouvel énoncé.
* **Usages linguistiques visés et économie cognitive :**
  * **Zéro emboîtement externe :** l'auditeur n'a pas à mémoriser qu'un bloc englobant reste ouvert pendant plusieurs phrases.
  * **Autonomie de chaque clause :** chaque proposition accumulée peut librement porter ses propres circonstants `$pre` / `$post`, ses modificateurs ou ses affectations de loci (`$l1`–`$l3`, `$esto`) sans générer d'empilement de clôtures `$ee`.
  * **Ordre strict avec `$pre` :** lorsqu'une proposition accumulée comporte un circonstant ou un modificateur antéposé (`$pre`), **`$acc <op>` doit toujours être placé en tête**, avant `$pre` (`$acc xor $pre non $v neiger $e`). Placer `$pre` avant `$acc` refermerait prématurément l'accumulation précédente.

> **Énoncé cible :** « Soit il pleut, soit il neige. »

```text
$acc xor $v pleuvoir $e $acc xor $v neiger $e
```

```mermaid
flowchart TD
    subgraph acc ["Accumulation @t4 - $acc xor (sans clôture globale)"]
        agg1(["agg1 : xor @t1"])
        subgraph g1 ["g1 @t2"]
            v1(v1 pleuvoir @t1) -->|subj @t1| ctx1([$ctx])
        end
        subgraph g2 ["g2 @t4"]
            v2(v2 neiger @t3) -->|subj @t3| ctx2([$ctx])
        end
        agg1 -->|"mem #1 @t2"| g1
        agg1 -->|"mem #2 @t4"| g2
    end
```

#### 2.3.4. L'interrogation partielle et les réponses elliptiques (`$wh`, `$ans`)
Pour interroger un constituant précis d'un énoncé (*qui, quoi, quel, où, quand, pourquoi, comment, combien*) sans déplacer de mots ni encoder de catégories sémantiques dans la grammaire, le Nuudiri introduit le nœud inconnu *in situ* **`$wh`** (*wh-word*) et le bloc de réponse elliptique **`$ans`** (*answer*).

* **1. Le nœud inconnu *in situ* (`$wh`) :**
  * **Sémantique graphique :** chaque occurrence de `$wh` instancie sur le Tableau Noir un **nœud inconnu** (`?1`, `?2`…) à l'emplacement exact du rôle interrogé (sujet, objet, tiers, verbe, qualificatif ou argument d'un circonstant `$post temps $a $wh $e`).
  * **Comportement syntaxique :** `$wh` se comporte comme un lexème tête (à l'instar de `$me` ou `$l1`). Il s'emploie **nu** (*qui / quoi*) ou **restreint par qualification** (`$wh homme` = *quel homme*, `$wh pomme rouge` = *quelle pomme rouge*), et peut être épinglé dans un locus en fin de slot (`$wh $l1`).
  * **Marquage illocutoire facultatif (`$pre question`) :** pour la Machine Virtuelle, la seule présence de `$wh` suffit à ouvrir le nœud `?1`. L'ajout de **`$pre question`** (ou `$post question`, voir section 2.4.2) reste toutefois recommandé à l'oral lorsque `$wh` apparaît tard dans la phrase, et distingue une **question directe** d'une **interrogative indirecte** (voir section 3.1.d).

* **2. Le bloc de réponse elliptique (`$ans`) :**
  ```text
  $ans <val_1> [$a <val_2> ... $a <val_k>] $e
  ```
  * **Syntagme averbal à séparateur `$a` (distinct d'`$abo`) :** `$ans` ouvre un bloc sans verbe dont les constituants sont obligatoirement séparés par `$a` et clos par `$e` (avec écriture optionnelle d'un locus en fin de slot avant `$a` ou `$e`). Contrairement à `$abo` (désormais mono-thème sans `$a`), `$ans` accepte plusieurs valeurs (pour les questions multiples) et admet les lexèmes, chaînes de qualification, agrégats `$agg`/`$set`/`$seq`, ancres (`$me`, `$you`, `$ctx`, **`$t`**), loci (`$l1`, `$l2`, `$l3`), filtre `$lst` (y compris `$lst $ctx <clé>`), promesse `$new $l_i`, ainsi que `$wh` pour une sous-inconnue laissée ouverte ; il n'enchâsse jamais de schéma prédicatif complet ni d'acte `$z`.
  * **Résolution différée et liaison (`bind`) :** dans un dialogue ou un récit, la suite immédiate d'une question n'est pas nécessairement sa réponse (un commentaire, une demande de répétition ou une narration pouvant s'intercaler). Lorsqu'il est énoncé, `$ans` rattache ses éléments à la **dernière question directe ouverte** sur le Tableau Noir en traçant un arc de résolution horodaté (**`bind @t_m`**) vers chaque nœud `?i` dans leur ordre linéaire d'apparition.
  * **Plafonnement pragmatique (jusqu'à 3 places `$wh`) :** par cohérence avec la valence verbale plafonnée à 3 actants, une question multiple comporte au plus **3 places `$wh`**, résolues dans l'ordre par `$ans`. Si l'une des inconnues reste ignorée, le locuteur laisse `$wh` dans le slot correspondant (`$ans Pierre $a $wh $e` : `Pierre` lie `?1`, tandis que `?2` reste ouvert).
  * **Réponse courte à une question totale :** face à une interrogation totale (`$pre question` sans `$wh`), `$ans oui $e` ou `$ans non $e` pointe directement vers la boîte questionnée.

* **3. Complémentarité avec `$pre`/`$post réponse` et effets de reprise :**
  * Pour formuler une réponse sous la forme d'une **phrase complète** (non elliptique), le locuteur utilise `$pre réponse` ou `$post réponse` (régime unaire de la triade, section 2.4.2).
  * En combinant `$ans ... $l_i $e` avec une prédication suivante (`$vso` / `$osv` + `$a $l_i`), on obtient un effet de **mise en relief suivie d'une reprise** permettant de préciser ou de renforcer la réponse (*« Un grand homme — c'est lui qui mange la pomme »*).

| Type d'échange | Syntaxe Nuudiri | Mécanisme sur le Tableau Noir |
| :--- | :--- | :--- |
| **Question sur un actant** (*« Qui mange une pomme ? »*) | `$pre question $svo $wh $a manger $a pomme $e` | `?1` occupe l'extrémité de l'arc `subj` (le préfixe `$pre question` est facultatif). |
| **Réponse elliptique simple** (*« Un grand homme. »*) | `$ans homme grand $e` | `n2(homme)` (← `grand`) trace l'arc `bind` vers `?1`. |
| **Question sur un circonstant** (*« Quand pleut-il ? »*) | `$v pleuvoir $e $post temps $a $wh $e` | `?1` est l'argument du circonstant binaire `$post temps`. |
| **Question multiple** (*« Qui mange quoi ? »*) | `$svo $wh $a manger $a $wh $e` | Instancie `?1` (`subj`) puis `?2` (`obj`). |
| **Réponse multiple partielle** (*« Pierre, mais je ne sais pas quoi. »*) | `$ans Pierre $a $wh $e` | `Pierre` lie `?1` ; `?2` demeure ouvert. |
| **Réponse phrase complète** (*« Pierre mange une pomme. »*) | `$pre réponse $svo Pierre $a manger $a pomme $e` | `$pre réponse` marque la valeur illocutoire globale sans arc `bind` interne. |

> **Énoncé cible (question, réponse différée et reprise de renforcement) :** « Qui mange la pomme ? [Pierre réfléchit.] — Un grand homme ; c'est lui qui mange la pomme. »

```text
$pre question $svo $wh $a manger $a pomme $l1 $e
$sv Pierre $a réfléchir $e
$ans homme grand $l2 $e
$vso manger $a $l2 $a $l1 $e
```

```mermaid
flowchart TD
    subgraph loci ["Loci"]
        r1["l1 : n1 (@t1)"]
        r2["l2 : n2 (@t3)"]
    end

    op_q["op1 : question @t1"] -->|mod @t1| g1

    subgraph g1 ["g1 @t1 - Question partielle"]
        v1(v1 manger @t1) -->|subj @t1| wh1(["?1 : $wh @t1"])
        v1 -->|obj @t1| n1(n1 pomme @t1)
    end

    subgraph g2 ["g2 @t2 - Narration intermédiaire"]
        v2(v2 réfléchir @t2) -->|subj @t2| n3(n3 Pierre @t2)
    end

    subgraph ans1 ["ans1 @t3 - Réponse elliptique"]
        n2(n2 homme @t3)
        q1[grand @t3] -->|qual @t3| n2
    end

    subgraph g3 ["g3 @t4 - Reprise de renforcement"]
        v3(v3 manger @t4)
    end

    n2 -.->|bind @t3| wh1
    v3 -.->|subj coref @t4| n2
    v3 -.->|obj coref @t4| n1
```

#### 2.3.5. Les actes formulaires et signaux pragmatiques compacts (`$z`)
Dans la parole spontanée, un petit noyau d'actes pragmatiques à très haute fréquence s'exprime comme des unités globales autonomes, sans actants lexicalisés : salutations (*« Bonjour »*, *« Au revoir »*), remerciements et excuses (*« Merci »*, *« Pardon »*), routines évaluatives (*« Bravo »*, *« Dommage »*), signaux d'alerte (*« Attention ! »*) ou injonctions formulaires figées (*« Silence ! »*, *« Halte ! »*, *« Courage ! »*).

##### a) Motivations d'usage et choix d'architecture
Le constructeur préfixe **`$z`** (pour *zéro argument syntaxique*, en prolongement à gauche de `$v` avalent) répond à quatre objectifs :

1. **Économie articulaire (loi de Zipf) :** éviter de répéter à l'oral une prédication performative lourde de 7 mots (`$svo $me $a merci $a $you $e`) ou injonctive de 7 mots (`$pre ordre $sv $you $a taire $e`) pour des routines quotidiennes.
2. **Séparation nette avec les syntagmes nominaux nus :** comme le Nuudiri autorise l'élision de `$x ... $e` sur une chaîne de qualification autonome (`homme petit`), laisser un lexème nu (`merci`) pour déclencher un acte complet créerait une ambiguïté syntaxique. Le préfixe `$z` ($\in P$) avertit explicitement la Machine Virtuelle qu'il s'agit d'un acte autonome.
3. **Maintien d'une Machine Virtuelle aveugle au lexique :** grâce à `$z`, le parseur n'a jamais à consulter le dictionnaire pour distinguer un acte formulaire d'un nom isolé ; la seule partition $W = P \sqcup L$ demeure suffisante.
4. **Couverture des injonctions formulaires (distinctes de l'impératif productif) :** `$z` accueille naturellement les ordres ou mises en garde figés à 0 argument (*« Attention ! »*, *« Stop ! »*, *« Silence ! »*, *« Courage ! »*), tandis que les impératifs productifs comportant des actants, des négations internes ou des nuances libres (*« Donne-moi ce livre ! »*, *« Ne pars pas ! »*) relèvent des schémas verbaux réguliers précédés de `$pre ordre` / `$pre conseil` / `$pre souhait`.

##### b) Syntaxe formelle et représentation sur le Tableau Noir (forme auto-close)
```text
$z <lexème>
```
* **Strictement auto-clos et non qualifiable :** `$z` consomme exactement **un seul lexème** ($\in L$), ne prend ni séparateur `$a`, ni clôture `$e`, et n'accepte pas de qualification interne (`qual`). L'intensification, la modalisation ou le rattachement d'un motif passent par la triade `$pre` / `$post` / `$ins` (`$z merci $post beaucoup`, `$z attention $post cause $a voiture $e`), dont l'opérateur unaire reste lui-même qualifiable (`$z merci $post beaucoup vraiment`).
* **Représentation compacte, arc `about` et horodatage honnête :** sur le Tableau Noir, `$z <lexème>` crée une boîte réifiée opaque `g_k @t_i` contenant un unique nœud atomique `n_j(<lexème> @t_i)`, sans arc actanciel interne, et trace un arc pragmatique **`about @t_i`** de `g_k` vers le sommet actuellement désigné par **`abo_actif`** (`$ctx` avant tout `$abo`, ou le nœud racine `r_j` du dernier `$abo` du cadre actif, figé à `@t_i`). L'horodatage pragmatique n'enregistre donc que le mot effectivement prononcé, sans injecter de nœuds ou d'arcs fantômes invisibles. Lorsqu'un `$z bonjour` est énoncé sans `$abo $you <nom>`, la résolution fine du destinataire relève des couches $E_{\text{sem}}$ et $E_{\text{corp}}$ (section 1.1).
* **Interactions avec `$e` et `$esto` :**
  * Comme `$z` $\in P$, un `$pre` unaire placé devant peut élider son `$e` (`$pre urgence $z attention`, `$pre ironie $z merci`).
  * Comme `$z` est clos dès la lecture de son unique lexème, il n'exige aucun `$e` même devant un syntagme nominal nu (`$z merci homme petit` est sans ambiguïté), et un bloc `$pre`/`$post`/`$ins` binaire encadrant un `$z` se ferme par un seul `$e` (sans `$ee`).
  * En l'absence de `$e` final, `$esto $l_i` ne s'applique pas directement à `$z` ; pour mémoriser un acte `$z` en vue d'une reprise (par exemple une citation directe), on l'encadre par `$opn <clé> $z <lexème> $cls <clé>` ou **`$opnmy <clé> <loc> [$a <all>] $z <lexème> $cls <clé>`**, puis on le rappelle via `$lst $ctx <clé>` (éventuellement épinglé dans un locus : `$lst $ctx <clé> $l1`).

##### c) Lien avec le lexique : non-dépliement et garde-fous
À l'inverse des 4 contractions syntaxiques de la section 2.2.4 (qui ne dépendent que de `P` et se décomposent mécaniquement) et du délimiteur primitif `$esto`, **`$z <lexème>` n'est jamais déplié dans le graphe du Tableau Noir**. Ce choix garantit que le graphe reste strictement **structural et pragmatique**, sans imposer de décomposition sémantique arbitraire (par ex. choisir entre `$svo $me $a saluer $a $you $e` et `$pre souhait $sv $you $a bien $e` pour *« Bonjour »*).

* **Rôle du dictionnaire (document dédié) :** chaque fiche d'un lexème autorisé derrière `$z` précise la valeur pragmatique de l'acte (salutation, remerciement, excuse, signal d'alerte, injonction simple…) et peut fournir, à titre **sémantique et pédagogique**, une paraphrase canonique en Nuudiri (pouvant mobiliser `$me`, `$you`, `$ctx`, `$svo`, `$pre`, etc.). La règle « non qualifiable » évite justement d'avoir à décider sur quel nœud interne d'une paraphrase hypothétique devrait se brancher un arc `qual`.
* **Erreurs lexicales vs syntaxiques :** l'emploi de `$z` devant un lexème dépourvu d'entrée formulaire dans le dictionnaire constitue une **erreur lexicale** (incompréhension pragmatique), et non une erreur de structure syntaxique.
* **Absence de règle automatique sur la classe du lexème :** la valeur sous `$z` est propre à chaque entrée lexicale afin d'éviter toute collision entre performatifs (`$z merci` = *« je te remercie »*, et non *« remercie ! »*), évaluatifs (`$z bravo`) et injonctions formulaires (`$z silence`, `$z stop`).
* **Garde-fous pour les gloses du lexique :** les paraphrases documentées dans le lexique restent strictement **0-aires** (aucun argument positionnel caché à mémoriser mot par mot), sans boucle récursive entre entrées `$z` et sans promesse `$new` laissée ouverte. *(Note : le filtre `$lst` reposant sur une tête lexicale explicite, une glose ne doit pas supposer que `$lst` sait désigner génériquement une boîte précédente quelconque.)*
* **Préservation des usages conceptuels :** employé hors de `$z`, le même lexème conserve son comportement ordinaire (`$svo $me $a merci $a $you $e` pour l'acte explicite ou le constat narratif ; `$abo merci $e` pour *« à propos du remerciement »*).

##### d) Contraintes d'enchâssement (limitation de la récursivité)
Afin de préserver la platitude linéaire et de bloquer toute récursivité cachée, le placement de `$z` obéit aux frontières suivantes :

* **Interdit dans les schémas prédicatifs (`$v`–`$isvo`), dans `$abo` et dans `$ans` :** `$z` produit une boîte d'acte complet et non un actant nominal. *(Face à une question directe, les réponses courtes `$ans oui $e` / `$ans non $e` restent distinctes de `$z` grâce à leur arc `bind`.)*
* **Interdit à l'intérieur d'un autre `$z` :** garanti structurellement, `$z` n'admettant qu'un unique lexème de `L`.
* **Autorisé au niveau racine :** tout énoncé autonome (`$z bonjour`, `$z attention`).
* **Autorisé dans une boîte de contexte (`$opn` / `$opnmy ... $cls`) :** permet de capturer un acte pour le rappeler via `$lst $ctx <clé>` ou rapporter une formule en discours direct avec ses véritables repères déictiques (`$opnmy salut $l1 $a $l2 $z bonjour $cls salut`, puis `$svoi $l1 $a dire $a $lst $ctx salut $a $l2 $e`).
* **Autorisé sous l'accumulateur plat (`$acc`) :** s'enchaîne sans parenthèse ouverte (`$acc suite $z attention $acc suite $pre ordre $sv $you $a freiner $e`, *« Attention, puis freine ! »*).
* **Autorisé avec la triade (`$pre`, `$post`, `$ins`) des deux côtés :**
  * *En boîte cible :* `$z merci $post beaucoup vraiment`, `$pre urgence $z attention`, `$z attention $post cause $a voiture $e`.
  * *En argument d'un régime binaire :* `$pre cause $a $z attention $e $sv $me $a freiner $e` *(un seul `$e` suffit ; si un `$post` unaire explicite qualifie le `$z`, sa clôture peut s'élider devant `$e` ou se contracter en `$ee`)*.

##### e) Usages typiques et graphes résultants

| Catégorie pragmatique | Exemples Nuudiri | Glose / portée indicative (lexique) |
| :--- | :--- | :--- |
| **Salutations et congés** | `$z bonjour`, `$z au-revoir` | Acte performatif adressé (`$me` → `$you`). |
| **Politesse et excuses** | `$z merci`, `$z pardon`, `$z merci $post beaucoup vraiment` | Acte performatif ; nuance externe via `mod`. |
| **Évaluatifs et interjections** | `$z bravo`, `$z dommage`, `$z zut` | Prise de position affective portant sur `$ctx`. |
| **Signaux et injonctions formulaires** | `$z attention`, `$z silence`, `$z stop`, `$z courage` | Alerte ou injonction figée sans actant lexical. |
| **Enchaînement / causalité** | `$pre cause $a $z attention $e $sv $me $a freiner $e` | Boîte `$z` rattachée par `cause` à une prédication. |
| **Discours rapporté / capture** | `$opnmy salut $l1 $a $l2 $z bonjour $cls salut` | Boîte rappelable par `$lst $ctx salut` (`abo_actif` localisé sur `ctx_k`). |
| **Formule adressée (vocatif)** | `$abo $you Pierre $z bonjour` | Arc `about` → `$you` (qualifié épisodiquement par `Pierre`, section 2.3.1.c). |

**Exemple 1 — Acte formulaire nuancé par `$post` unaire qualifié :**
> **Énoncé cible :** « Merci vraiment beaucoup ! »

```text
$z merci $post beaucoup vraiment
```

```mermaid
flowchart TD
    ctx1([$ctx])

    subgraph g1 ["g1 @t1 - Schéma $z (auto-clos)"]
        n1(n1 merci @t1)
    end

    op1["op1 : beaucoup @t2"] -->|mod @t3| g1
    q1[vraiment @t3] -->|qual @t3| op1
    g1 -->|about @t1| ctx1
```

**Exemple 2 — Acte formulaire enchâssé dans un `$pre` binaire (clôture `$e` simple) :**
> **Énoncé cible :** « À cause du signal "Attention !", j'ai freiné. »

```text
$pre cause $a $z attention $e $sv $me $a freiner $e
```

```mermaid
flowchart TD
    ctx1([$ctx])

    subgraph g1 ["g1 @t1 - Schéma $z (dans $pre binaire)"]
        n1(n1 attention @t1)
    end

    subgraph g2 ["g2 @t4 - Bloc principal ($sv)"]
        v1(v1 freiner @t3) -->|subj @t3| m1([$me])
    end

    g1 -->|about @t1| ctx1
    g1 -->|cause @t4| g2
```

#### 2.3.6. Auto-réparation pragmatique (`$fix`) et étiquette `slip`
Conçue pour la parole spontanée, la particule **`$fix`** signale un **raté** ou un **lapsus** (*slip*). Fidèle au modèle en ajout seul du Tableau Noir, elle n'efface rien : elle appose l'étiquette pragmatique **`slip @t_m`** sur les éléments créés par l'unité annulée, qui demeure lisible par $E_{\text{sem}}$ et $E_{\text{corp}}$ sans être tenue pour solide par la Machine Virtuelle.

* **Deux formes syntaxiques (sans clôture `$e`, sans chirurgie fine) :**
  * **`$fix` (nu) :** marque `slip` l'unité de haut niveau **en cours de construction ou tout juste construite**. *(Micro-contrainte : juste après un `$fix` nu, un syntagme autonome qualifiant `$ctx` doit s'écrire `$x $ctx ... $e`.)*
  * **`$fix $ctx <clé>` :** marque `slip` la boîte de contexte nommée `<clé>` (symétrique de `$lst $ctx <clé>`).
* **Granularité atomique (« tout-ou-rien ») et interdiction de `$fix $fix` :**
  * **Cibles de `$fix` nu :** `$abo` ; un **bloc de prédication complet** `$pre* + noyau ($v–$isvo ou $z) + $post*` (un `$fix` sur un `$pre` ou un `$post` — y compris binaire — invalide tout le bloc avec les `$pre`/`$post` déjà posés) ; un **`$ins` isolé** (sans invalider le contexte englobant) ; `$ans` ; une chaîne **`$acc <op>` complète** (invalidation rétroactive et libération immédiate de l'accumulateur et de `<op>`).
  * **Cible de `$fix $ctx <clé>` :** si `<clé>` est encore ouvert, la boîte est marquée `slip`, **refermée immédiatement**, et le cadre parent `($me, $you, $ctx)` est restauré (pour ne pas rester piégé dans un `$opnmy` avorté). Si `<clé>` est déjà fermé, la dernière boîte `<clé>` active est marquée `slip`.
  * **Un seul cran à la fois :** l'enchaînement direct **`$fix $fix`** est exclu (pas de pile d'annulation). En revanche, enchaîner des reprises successives (`P1 $fix P2 $fix P3`) reste permis.
* **Absence de *rollback* silencieux (état `suspect`) :**

| Élément touché par l'unité `slip` | Statut sur le Tableau Noir / VM | Conséquence pour la suite |
| :--- | :--- | :--- |
| **Nœuds, arcs et boîtes créés dedans** | `slip @t_m` (conservés) | Ignorés par `$lst` et `$lst $ctx`. |
| **Nœuds anciens simplement lus** | Inchangés (valides) | Seul l'arc issu de l'unité annulée passe `slip @t_m`. |
| **Locus écrit (`$l1`–`$l3`), `$t` ou `abo_actif`** | **`suspect`** | Erreur en lecture tant qu'il n'est pas réécrit explicitement. |
| **Promesse `$new $l_i`** | Créée : `slip` ; résolue : rouverte / `suspect` | Évite de valider une cataphore sur un contenu annulé. |
| **Pile `($oth, $prv)`** | Sommet **`suspect`** sur **création** uniquement (`auto-push` ou `$oth`) | Erreur en lecture du sommet ; jamais affecté par une simple lecture. Un `$oth` ultérieur empile en LIFO pur (pousse le sommet `suspect` en `$prv`). |

> **Énoncé cible :** « Un homme mange un gâteau — oups, un homme mange une baguette. »

```text
$svo homme $a manger $a gâteau $e $fix
$svo homme $a manger $a baguette $e
```

*(Ici `gâteau` avait été créé par auto-push : son sommet de pile passe `suspect`, `g1` et ses arcs sont marqués `slip @t2`, tandis que `homme` n'est pas affecté s'il existait déjà avant `g1` — ou passe `suspect` uniquement s'il a été créé dans `g1`.)*

---

### 2.4. Circonstants complexes, logique et modalité (La triade `$pre`, `$post`, `$ins`)

Sur le Tableau Noir, les trois constructeurs **`$pre`** (antéposé), **`$post`** (postposé) et **`$ins`** (incise de contexte) ont une fonction graphique unique : **attacher un élément externe à une boîte cible** (la boîte prédicative principale pour `$pre`/`$post`, ou l'ancre `$ctx` de la scène active pour `$ins`).

Grâce à la disjonction syntaxique entre l'ensemble fermé des particules grammaticales ($P$) et l'ensemble ouvert des lexèmes ($L$), chacun de ces trois constructeurs admet nativement **deux régimes syntaxiques sans aucune ambiguïté** :

| Régime | Syntaxe canonique (complète) | Rôle du lexème ($\in L$) | Arc produit sur le Tableau Noir |
| :--- | :--- | :--- | :--- |
| **Binaire** (avec `$a`) | `$pre <relation> $a <complexe> $e`<br>`$post <relation> $a <complexe> $e`<br>`$ins <relation> $a <complexe> $e` | Étiquette d'arc (`temps`, `cause`, `condition`…) | `g_complexe --\|<relation>\|--> g_cible` |
| **Unaire** (sans `$a`) | `$pre <opérateur> $e`<br>`$post <opérateur> $e`<br>`$ins <opérateur> $e` | Nœud opérateur qualifiable (`non`, `probable très`…) | `op1 --\|mod\|--> g_cible` |

* **Discrimination déterministe sans pile syntaxique :** après avoir lu `$pre`, `$post` ou `$ins` suivi d'un lexème ($\in L$), la Machine Virtuelle regarde le mot suivant :
  * s'il s'agit de **`$a`** ($\in P$), elle bascule en **régime binaire** et attend un sous-graphe complexe fermé par `$e` ;
  * en l'absence de `$a`, elle bascule en **régime unaire** : le lexème ($\in L$, éventuellement qualifié par juxtaposition ou `$q`) constitue directement le nœud opérateur qui modifie la boîte cible.

---

#### 2.4.1. Régime binaire : circonstants complexes et relations inter-propositionnelles
En régime binaire, la nature de la relation est portée par un lexème ordinaire ($\in L$), ce qui évite de consommer des particules grammaticales ($\in P$) pour chaque conjonction :

* **Usages linguistiques visés :**
  * *Circonstants de temps, lieu, manière, instrument, contrepartie :* `temps`, `lieu`, `avant`, `après`, `pendant`, `moyen`, `contre`.
  * *Relations causales et explicatives :* `cause` (unifie en un seul mécanisme la subordination *parce que / puisque* et la coordination *car* du français).
  * *Relations d'opposition et de concession :* `opposition`, `concession` (*mais*, *or*, *bien que*, *cependant*).
  * *Relations conditionnelles et hypothétiques :* `condition`, `hypothèse` (*« Si P, alors Q »* via `$pre condition $a P $ee Q`, ou *« Q à condition que P »* via `Q $post condition $a P $ee`).
* **Parti pris structural :** conformément à l'architecture du Nuudiri, la Machine Virtuelle reste strictement topologique : elle trace l'arc étiqueté `condition` entre les deux boîtes sans évaluer leur valeur de vérité, laissant à l'interlocuteur humain l'interprétation non factive de l'hypothèse.
* **Exclusion d'`$abo` en régime binaire :** un bloc `$pre`, `$post` ou `$ins` en régime binaire n'enchâsse jamais de constructeur `$abo`. Pour poser ou changer de thème avant une subordonnée, on place `$abo` en amont du bloc englobant.

> **Énoncé cible (circonstants multiples) :** « Quand j'étais enfant, et que j'habitais à la campagne, je buvais du lait, chaque matin, avant de commencer la journée. »

* *Circonstant antéposé 1 :* `$pre temps $a $sv $me $a être-enfant $ee` → crée `g1` et la place en attente.
* *Circonstant antéposé 2 :* `$pre temps $a $svo $me $a habiter $a campagne $ee` → crée `g2` et la place en attente.
* *Bloc principal :* `$svo $me $a boire $a lait $e` → crée `g3` et rattache immédiatement `g1` et `g2` vers `g3` (`temps`).
* *Circonstant postposé 1 :* `$post temps $a matin chaque $e` → crée `g4` et la rattache vers `g3` (`temps`).
* *Circonstant postposé 2 :* `$post avant $a $svo $me $a commencer $a journée $ee` → crée `g5` et la rattache vers `g3` (`avant`).

*(Note graphique : pour la lisibilité, les horodatages, les identifiants de nœuds et la fusion des coréférences vers `$me` sont omis dans ce diagramme.)*

```mermaid
flowchart TD
    subgraph g1 [g1 - $pre 1]
        v1(être-enfant) -->|subj| m1([$me])
    end

    subgraph g2 [g2 - $pre 2]
        v2(habiter) -->|subj| m2([$me])
        v2 -->|obj| n1(campagne)
    end

    subgraph g3 [g3 - Bloc principal]
        v3(boire) -->|subj| m3([$me])
        v3 -->|obj| n2(lait)
    end

    subgraph g4 [g4 - $post 1]
        n3(matin)
        q1[chaque] -->|qual| n3
    end

    subgraph g5 [g5 - $post 2]
        v4(commencer) -->|subj| m4([$me])
        v4 -->|obj| n4(journée)
    end

    g1 -->|temps| g3
    g2 -->|temps| g3
    g4 -->|temps| g3
    g5 -->|avant| g3
```

---

#### 2.4.2. Régime unaire : négation, modalité et cadrage propositionnel
En régime unaire, `$pre`, `$post` et `$ins` prennent directement pour opérateur un lexème ($\in L$, éventuellement qualifié par juxtaposition ou `$q`), relié à la boîte cible par l'arc **`mod`** (lu « modalise / modifie »).

* **Usages linguistiques visés :**
  * **Négation propositionnelle :** nier une prédication complète (*« Il est faux que… »* / négation globale de phrase via `$pre non $e ...`), en complément de la négation focale intra-syntagmatique portée par `qual` (`pomme rouge non` = *« une pomme non rouge »*).
  * **Modalité épistémique et déontique :** exprimer la probabilité, la possibilité, l'obligation ou le souhait à l'échelle de l'événement entier (`possible`, `probable très`, `obligatoire`, `souhaitable`).
  * **Force illocutoire et registre de scène :** marquer globalement l'interrogation (`question`, en complément de `$wh` en section 2.3.4), la réponse complète (`réponse`), l'exclamation ou le statut narratif d'une scène complète (`$ins cauchemar $e`).
* **Attachement parallèle et gestion des portées :** conformément à la règle générale de la triade (2.4.1), plusieurs `$pre` ou `$post` unaires encadrant une même prédication s'y rattachent toujours **en parallèle** (sans imbrication entre eux). Pour hiérarchiser une modalité et une négation sans récursion, on combine qualification interne (`qual`) et modification externe (`mod`) :
  * *« Il est probable qu'il ne pleuve pas »* ($\text{probable}(\text{non}(\text{pleuvoir}))$) : `non` qualifie le verbe à l'intérieur de la boîte `g1`, et `probable` modifie `g1` depuis l'extérieur (`$pre probable $v pleuvoir non $e`, ou avec mise en locus `$v pleuvoir non $esto $l1 $post probable $e`).
  * *« Il n'est pas probable qu'il pleuve »* ($\text{non}(\text{probable})(\text{pleuvoir})$) : `non` qualifie directement l'opérateur `probable` (`$pre probable non $v pleuvoir $e`).

##### Règles d'élision du `$e` en régime unaire
Alors que le `$e` final est **toujours obligatoire en régime binaire**, la forme canonique unaire (`$pre <op> $e`, `$post <op> $e`, `$ins <op> $e`) autorise l'**élision du `$e` de clôture** chaque fois que la frontière droite est garantie par une particule de $P$ ou par la fin du flux :

1. **Élision devant toute particule grammaticale ($\in P$) :**
   * Pour **`$pre <op> [$e]`**, le `$e` est **toujours élidable** devant le bloc principal ou devant un autre `$pre`, puisque ceux-ci débutent obligatoirement par une particule de $P$ (`$v`, `$svo`, `$z`, `$pre`…).
   * Pour **`$post <op> [$e]`** et **`$ins <op> [$e]`**, le `$e` est **élidable** dès que l'instruction suivante commence par une particule de $P$ (autre `$post`, nouvelle phrase `$svo`/`$z`/`$abo`/`$acc`/`$opn`/`$opnmy`, fermeture `$cls`, réparation `$fix`, ou ancre `$t` / locus `$l1`–`$l3` ouvrant un syntagme autonome comme `$t fatigué` ou `$l1 fatigué`).
2. **Élision en fin de tour de parole :** à la fin d'un énoncé isolé, le `$e` final d'un `$post` unaire peut être omis sans ambiguïté.
3. **Maintien obligatoire de `$e` devant un lexème nu ($\in L$) :** après un `$post` ou `$ins` unaire, le `$e` reste **obligatoire** uniquement si l'énoncé suivant commence directement par un lexème ($\in L$), c'est-à-dire une chaîne de qualification autonome dont l'encadrement `$x ... $e` a été élidé (`homme petit`). À défaut, le locuteur peut rétablir `$x` sur le syntagme suivant (`$v pleuvoir $e $post probable très $e homme petit` ou `$v pleuvoir $e $post probable très $x homme petit $e`).
4. **Contraction `$ee` :** lorsqu'une proposition terminée par un `$post` unaire explicite est enchâssée dans un bloc binaire, les deux clôtures consécutives se contractent en **`$ee`**.

| Énoncé français | Forme canonique (explicite) | Forme courante (avec élision) | Règle appliquée |
| :--- | :--- | :--- | :--- |
| *« Il ne pleut pas. »* | `$pre non $e $v pleuvoir $e` | `$pre non $v pleuvoir $e` | Borné à droite par `$v` ($\in P$). |
| *« Il est probable qu'il ne pleuve pas. »* | `$pre probable $e $v pleuvoir non $e` | `$pre probable $v pleuvoir non $e` | `non` qualifie `pleuvoir` ; `$pre` borné par `$v` ($\in P$). |
| *« Il n'est pas probable qu'il pleuve. »* | `$pre probable non $e $v pleuvoir $e` | `$pre probable non $v pleuvoir $e` | `non` qualifie `probable` ; `$pre` borné par `$v` ($\in P$). |
| *« Il pleut, très probablement. »* | `$v pleuvoir $e $post probable très $e` | `$v pleuvoir $e $post probable très` | Fin d'énoncé. |
| *« Il pleut très probablement. Un petit homme… »* | `$v pleuvoir $e $post probable très $e $x homme petit $e` | `$v pleuvoir $e $post probable très $e homme petit` | Lexème nu `homme` ($\in L$) : maintien de `$e` (ou de `$x`). |
| *« Parce qu'il pleut probablement, je reste. »* | `$pre cause $a $v pleuvoir $e $post probable $e $e $sv $me $a rester $e` | `$pre cause $a $v pleuvoir $e $post probable $ee $sv $me $a rester $e` | Contraction `$e` + `$e` → `$ee`. |

```mermaid
flowchart TD
    subgraph loci ["Loci @t2"]
        r1["l1 : g1"]
    end

    op1["op1 : probable @t3"] -->|mod @t3| g1

    subgraph g1 ["g1 @t2 - $v pleuvoir non $esto $l1 $post probable $e"]
        v1(v1 pleuvoir @t1) -->|subj @t1| ctx([$ctx])
        q1[q1 non @t1] -->|qual @t1| v1
    end
```

---

#### 2.4.3. Portée globale sur un contexte par incise (`$ins`)
À l'intérieur d'une boîte de contexte ouverte (`$opn <clé> ... $cls <clé>` ou `$opnmy <clé> ... $cls <clé>`), le constructeur **`$ins`** (*insert*) qualifie ou modalise **l'ensemble de la scène** en pointant directement vers l'ancre interne **`([$ctx])`** du contexte actif le plus interne.

* **Placement libre (entrelacement) :** contrairement à `$pre`/`$post` qui encadrent une prédication unique, les incises `$ins` (binaires ou unaires) peuvent être énoncées **avant**, **après**, ou **entrelacées** avec les prédications principales du contexte. Comme la boîte de contexte existe déjà dès `$opn` / `$opnmy`, la Machine Virtuelle rattache immédiatement chaque `$ins` sans tampon d'attente.

> **Énoncé cible :** « [Début balade] Dimanche dernier, j'ai marché. Il pleuvait. J'ai vu un cerf. C'était dans une grande forêt. [Fin balade] »

* *Ouverture du contexte :* `$opn balade` → crée la boîte `ctx_b` et son ancre interne `$ctx`.
* *Incise 1 (au début) :* `$ins temps $a dimanche dernier $e` → crée `c1` et pointe vers `$ctx` (`temps`).
* *Prédication principale 1 :* `$sv $me $a marcher $e` → crée `g1` dans `ctx_b`.
* *Incise 2 (entrelacée) :* `$ins météo $a $sv pluie $a tomber $ee` → crée `c2` et pointe vers `$ctx` (`météo`).
* *Prédication principale 2 :* `$svo $me $a voir $a cerf $e` → crée `g2` dans `ctx_b`.
* *Incise 3 (en fin de scène) :* `$ins lieu $a forêt grand $e` → crée `c3` et pointe vers `$ctx` (`lieu`).
* *Fermeture du contexte :* `$cls balade` → clôt `ctx_b` (rappelable ultérieurement par `$lst $ctx balade`).

```mermaid
flowchart TD
    subgraph ctx_b [ctx_b : balade]
        anchor([$ctx])

        subgraph c1 [c1 - $ins 1]
            n1(dimanche)
            q1[dernier] -->|qual| n1
        end

        subgraph g1 [g1]
            v1(marcher) -->|subj| m1([$me])
        end

        subgraph c2 [c2 - $ins 2]
            v2(tomber) -->|subj| n2(pluie)
        end

        subgraph g2 [g2]
            v3(voir) -->|subj| m2([$me])
            v3 -->|obj| n3(cerf)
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

---

## 3. Patrons syntaxiques et constructions complexes (Applications)

Les constructions qui suivent n'introduisent aucun mot-clé supplémentaire dans la Machine Virtuelle : elles résultent directement de la combinaison des mécanismes définis en section 2, sans jamais calquer l'enchâssement de surface des langues naturelles.

### 3.1. Les propositions complétives (proposition en place d'actant)
Le Nuudiri ne reproduit pas l'enchâssement de surface des complétives françaises (*« que… »*). Une proposition jouant le rôle de sujet ou d'objet est traitée comme une **boîte réifiée** référencée par un arc `coref` (via `$esto` pour une proposition unique, ou `$opn`/`$opnmy ... $cls` pour un contenu multi-phrases), selon plusieurs ordres pragmatiques :

#### a) Ordre anaphorique : contenu d'abord (`$esto` → `$l1`)
> **Énoncé cible :** « Je pense qu'un chien vole. »

* *À $t_1$ :* `$sv chien $a voler $esto $l1` → crée `g1 @t1` et enregistre `l1 : g1`.
* *À $t_2$ :* `$svo $me $a penser $a $l1 $e` → crée `g2 @t2` et branche l'objet de `penser` sur `g1`.

*(**13 mots** au total, sans clé lexicale.)*

#### b) Ordre cataphorique : verbe d'abord (`$new $l1` → `$esto $l1`)
> **Énoncé cible :** « Je pense à ceci : un chien vole. »

* *À $t_1$ :* `$svo $me $a penser $a $new $l1 $e` → crée `g1 @t1` avec un arc `obj` en attente sur `$l1`.
* *À $t_2$ :* `$sv chien $a voler $esto $l1` → crée `g2 @t2` et résout la promesse `$l1` vers `g2`.

*(**14 mots** au total.)*

```mermaid
flowchart TD
    subgraph loci [Loci]
        r1["l1 : g2 (réservé @t1, lié @t2)"]
    end

    subgraph g1 [g1 @t1]
        v1(penser @t1) -->|subj| m1([$me])
    end

    subgraph g2 [g2 @t2]
        v2(voler @t2) -->|subj| n1(chien @t2)
    end

    v1 -.->|obj coref @t2| g2
```

#### c) Complétive sujet et thématisation d'une proposition (`$abo` + `$l1`)
Si `$abo` ne peut jamais enchâsser directement un schéma `$svo`, il peut en revanche **thématiser une boîte déjà réifiée** via un locus (`$l1`–`$l3`) ou via `$lst $ctx <clé>` :

> **Énoncé cible :** « Qu'un chien vole, cela m'étonne. »

```text
$sv chien $a voler $esto $l1
$abo $l1
$vso étonner $ata $me $e
```

#### d) Les interrogatives indirectes (`$wh` + `$new $l1` / `$esto $l1`)
Aucune particule dédiée n'est requise pour l'interrogation indirecte : il suffit de réifier (sans `$pre question`) une proposition contenant un nœud inconnu **`$wh`** via `$esto $l1` (et éventuellement `$new $l1` en cataphore) :

> **Énoncé cible :** « Je sais qui mange une pomme. »

```text
$svo $me $a savoir $a $new $l1 $e
$svo $wh $a manger $a pomme $esto $l1
```

---

### 3.2. Les propositions relatives (partage d'un nœud entité)
Sur le Tableau Noir, une relative correspond à **deux prédications partageant un même nœud entité** via coréférence (`coref`), sans pronom relatif ni enchâssement. Trois stratégies pragmatiques sont disponibles selon le relief recherché :

#### a) Flux plat avec locus `$l1` (identification d'abord)
> **Énoncé cible :** « L'homme qui porte un chapeau mange une pomme. »

```text
$svo homme $l1 $a porter $a chapeau $e
$vso manger $a $l1 $a pomme $e
```
La seconde proposition rappelle `$l1` en lecture (`$vso` y place un focus sur l'action, sans écart de longueur face à `$svo $l1 $a manger $a pomme $e` — **15 mots** au total dans les deux cas). *(Avec le cache LIFO de la section 2.2.1, le locuteur peut aussi simplement répéter `homme` nu sans immobiliser `$l1` : `$svo homme $a porter $a chapeau $e $vso manger $a homme $a pomme $e`, **14 mots**.)*

#### b) Thématisation préalable d'un pivot par `$abo` (`$t` / `$ata` / `$ate`)
Lorsque l'entité partagée porte des qualificatifs ou sert de pivot à plusieurs prédications, `$abo` l'isole en tête comme thème actif `$t`, sans clé à mémoriser :

> **Énoncé cible :** « Je mange la pomme rouge que Pierre a cueillie. »

```text
$abo pomme rouge
$svo Pierre $a cueillir $ate
$svo $me $a manger $ate
```

*(**13 mots** au total, contre **16 mots** en ligne avec `$l1` — `$svo Pierre $a cueillir $a pomme rouge $l1 $e` + `$svo $me $a manger $a $l1 $e` — et **17 mots** dans la version historique d'`$abo` multi-thèmes.)*

```mermaid
flowchart TD
    subgraph abo ["abo1 @t1 : $abo pomme rouge"]
        n1(n1 pomme @t1)
        q1[rouge @t1] -->|qual @t1| n1
    end

    subgraph g2 ["g2 @t2 : $svo Pierre $a cueillir $ate"]
        v2(v2 cueillir @t2) -->|subj @t2| n2(n2 Pierre @t2)
    end

    subgraph g3 ["g3 @t3 : $svo $me $a manger $ate"]
        v3(v3 manger @t3) -->|subj @t3| m1([$me])
    end

    v2 -.->|"obj coref ($t) @t2"| n1
    v3 -.->|"obj coref ($t) @t3"| n1
```

##### Variante à pivots multiples (double relative en cascade)
> **Énoncé cible :** « L'homme qui porte le chapeau que j'ai acheté mange une pomme. »

```text
$abo homme
$vso porter $ata chapeau $l1 $e
$svo $me $a acheter $a $l1 $e
$vso manger $ata pomme $e
```
* **Pragmatique :** `$abo` installe le protagoniste principal (`homme`) comme `$t` persistant ; seul le pivot secondaire (`chapeau`) mobilise un locus (`$l1`). La phrase médiane (`$svo $me $a acheter $a $l1 $e`) ne réinitialise pas `$t`, qui reste immédiatement disponible dans `$vso manger $ata pomme $e`.
* **Économie :** **20 mots** au total (avec un seul locus et zéro clé), contre **23 mots** en ligne sans `$abo` (`$svo homme $l1 $a porter $a chapeau $l2 $e` + `$svo $me $a acheter $a $l2 $e` + `$vso manger $a $l1 $a pomme $e`) et **26 mots** dans l'ancienne version à `$abo` multi-thèmes.

##### Arbitrage économie vs continuité thématique (`$svo` + `$ate` vs `$osv` + `$t`)
Sur l'exemple précédent (*« Je mange la pomme rouge que Pierre a cueillie »*), le locuteur choisit selon sa priorité pragmatique :

* **Priorité à l'économie (`$svo` + `$ate`, 13 mots) :** `$svo Pierre $a cueillir $ate` et `$svo $me $a manger $ate` placent le pivot `$t` en finale pour bénéficier de `$ate`.
* **Priorité au maintien du thème (`$osv` + `$t`, 17 mots) :** `$abo pomme rouge`, `$osv $t $a Pierre $a cueillir $e` et `$osv $t $a $me $a manger $e` renoncent à la contraction pour garder l'objet thématisé `$t` en tête de chaque proposition (*« Cette pomme rouge, Pierre l'a cueillie ; cette pomme rouge, je la mange »*).

#### c) Précision après coup par cataphore (`$new $l1` → `$l1`)
> **Énoncé cible :** « Je mange une pomme — celle que Pierre a cueillie. »

```text
$svo $me $a manger $a $new $l1 $e
$svo Pierre $a cueillir $a pomme $l1 $e
```
*(**16 mots** au total.)*

---

### 3.3. Coordinations complexes, conditionnelles et portée des modalités

#### a) Alternatives entre propositions entières (`$acc`)
> **Énoncé cible :** « Ou bien Pierre lit un livre, ou bien Marie écrit une lettre. »

```text
$acc xor $svo Pierre $a lire $a livre $e
$acc xor $svo Marie $a écrire $a lettre $e
```

#### b) Conditionnelles et reprise d'hypothèse (`$pre condition`)
> **Énoncé cible :** « S'il pleut demain, je resterai à la maison. »

```text
$pre condition $a $v pleuvoir $e $post temps $a demain $ee
$sv $me $a rester $e $post lieu $a maison $e
```
*(La contraction finale `$ee` de la première ligne ferme simultanément `$post temps $a demain $e` et l'enveloppe conditionnelle `$pre condition $a ... $e`.)*

```mermaid
flowchart TD
    subgraph g1 ["g1 @t3 - Hypothèse ($pre condition)"]
        v1(v1 pleuvoir @t1) -->|subj @t1| ctx([$ctx])
        subgraph g_t ["g_t @t2 - $post temps"]
            n1(n1 demain @t2)
        end
        g_t -->|temps @t2| v1
    end

    subgraph g2 ["g2 @t4 - Conséquence"]
        v2(v2 rester @t4) -->|subj @t4| m1([$me])
    end

    subgraph g_l ["g_l @t5 - $post lieu"]
        n2(n2 maison @t5)
    end

    g1 -->|condition @t4| g2
    g_l -->|lieu @t5| g2
```

#### c) Contrastes de portée pour la négation et la modalité
La séparation entre qualification interne (`qual`) et modification propositionnelle (`$pre`/`$post` unaire) permet de lever sans ambiguïté les portées de la négation :

* **Négation focale sur l'objet (*« Pierre mange une pomme pas rouge »*) :**
  ```text
  $svo Pierre $a manger $a pomme rouge non $e
  ```
* **Négation focale sur le verbe (*« Pierre ne mange pas la pomme [il la regarde] »*) :**
  ```text
  $svo Pierre $a manger non $a pomme $e
  ```
* **Négation propositionnelle globale (*« Il n'est pas vrai que Pierre mange une pomme »*) :**
  ```text
  $pre non $svo Pierre $a manger $a pomme $e
  ```

---

### 3.4. Discours rapporté direct et prise de rôle (`$opnmy`)
Grâce à `$opnmy` (section 2.3.2), le discours rapporté direct bascule simultanément `$me`, `$you`, `$ctx`, `$t` et `abo_actif` sans aucune variable supplémentaire ni réinitialisation manuelle à la fermeture.

#### a) Citation directe avec épinglage des loci dans l'en-tête
> **Énoncé cible :** « Pierre a dit à Marie : "Je te donne un livre." »

```text
$opnmy parole Pierre $l1 $a Marie $l2
$svoi $me $a donner $a livre $a $you $e
$cls parole
$svoi $l1 $a dire $a $lst $ctx parole $a $l2 $e
```
*(Les expressions `Pierre $l1` et `Marie $l2` sont évaluées dans le cadre parent avant la bascule : les loci `$l1` et `$l2` restent donc disponibles après `$cls parole` pour attribuer la parole à Pierre et Marie.)*

#### b) Citations directes imbriquées (restauration automatique par `$cls`)
> **Énoncé cible :** « Pierre m'a dit : "Marie m'a dit : ‘Je pars !’ Et je reste." »

```text
$opnmy p1 Pierre $l1 $a $me
  $opnmy p2 Marie $l2 $a $me
    $sv $me $a partir $e
  $cls p2
  $sv $me $a rester $e
$cls p1
```
À la fermeture `$cls p2`, le quintuplet `($me, $you, $ctx, $t, abo_actif)` revient automatiquement sur `p1` (Pierre parle au narrateur) ; à la fermeture `$cls p1`, il revient au cadre racine du narrateur.