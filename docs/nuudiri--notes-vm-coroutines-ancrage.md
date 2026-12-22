# Nuudiri : notes de conception de la VM (coroutines, ancrage automatique, `$v` et `$z`)

> *Statut : Mémo d'architecture / décisions issues du débrief du second test de dialogue (la boulangerie) — non encore intégrées à `nuudiri--interpretation-en-graphes-de-la-syntaxe_8.md`*

Ce document consigne les clarifications et arbitrages pris pour la future spécification de la Machine Virtuelle (VM) du Nuudiri : terminologie, distinction pointeurs/valeurs (`han`, `p1`, `p2`), modèle de dialogue à coroutines avec `$t` partagé, gestion de `suspect` / `slip`, portée de la pile LIFO `($oth, $prv)` et règles minimalistes sur `$v` et `$z`.

> **Licence :** Nuudiri, une langue construite. Copyright (C) 2015-2026 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) — Licence Creative Commons BY-NC-SA. ![](../pictures/CC-BY-NC-SA.png)

---

## 1. Terminologie retenue

Afin d'éviter les glissements entre niveaux d'analyse, trois termes distincts sont fixés :

| Terme | Périmètre | Exemples |
| :--- | :--- | :--- |
| **Ancrage** (*ancrage automatique*, *réinitialisation de l'ancrage*) | Mécanisme général de la VM reliant les repères d'énonciation (`$me`, `$you`, `$ctx`) et la résolution par défaut de `$t` (terme préféré à « cadrage » pour rester productif avec la notion d'ancre). | Mode `Auto{}` à $t_0$ ; retour à `Auto{}` via `$abo $me`. |
| **Thématisation** (*topic*) | Désignation explicite de ce dont on parle via `$abo` et le registre `$t`. | `$abo baguette $set $prv croissant $l1`. |
| **Focalisation** (*focus*) | Mise en relief ou contraste pragmatique obtenu par promotion d'un constituant en tête d'énoncé. | `$osv`, `$osvi`, `$isvo`, `$vso`. |

---

## 2. Séparation formelle : valeurs du Tableau Noir vs pointeurs de la VM

Par analogie avec C++, les **ancres** ne doivent pas être confondues avec les **nœuds** qu'elles désignent :

* **Valeurs (nœuds immuables alloués sur le Tableau Noir, type `NodeId`) :**
  * **Constantes internes invisibles** (absentes de la syntaxe concrète $P$, donc écrites **sans `$`**) :
    * `han` (*Here and Now*) : situation d'énonciation initiale (« ici et maintenant »). Gardée strictement interne au modèle (pas de particule `$han` $\in P$ pour l'instant).
    * `p1`, `p2` : les deux interlocuteurs d'une scène dyadique. Ils jouent un double rôle : énonciateurs pointés par les coroutines et nœuds d'actants ordinaires sur le Tableau Noir (cibles possibles de `subj`, `obj`, `iobj`, `self`, `selves`, `coref`, `bind`, `$l1`–`$l3`, `$t`, etc.).
  * **Objets créés dynamiquement** : nœuds lexicaux `n_k`, verbes `v_k`, agrégats `agg_k`, inconnues `?i`, boîtes `g_k` et `ctx_k` (ainsi que `me_k`, `you_k` dans `$opnmy`).
* **Pointeurs et registres mutables de la VM :** `$me`, `$you`, `$ctx`, `$t`, `$l1`–`$l3`, registre d'accumulation `$acc`, pointeur de question directe ouverte et tampons d'attente pré-verbaux / `$pre`.
* **Invariant de ciblage (jamais d'arc) :** tous les pointeurs référentiels de la VM pointent exclusivement vers des **nœuds** ou des **boîtes**, jamais vers des arcs. Seules deux structures internes non référentielles dérogent à cette vue :
  * une promesse **`$new $l_i`** mémorise un *arc pendant* (sommet source + rôle) jusqu'à sa résolution ;
  * un constructeur binaire `$pre`/`$post`/`$ins <relation> $a ...` mémorise en attente une *étiquette lexicale d'arc* (non un pointeur vers un arc existant).
* **Déréférencement figé à `@t_k` :** tout arc tracé sur le Tableau Noir stocke la valeur déréférencée (`*ptr`, un `NodeId` fixe à `@t_k`), jamais un pointeur vers un registre mutable de la VM.

---

## 3. Modèle de dialogue : coroutines, `$you` singulier et `$t` partagé

### 3.1. Coroutines plutôt que threads
Le flux sonore étant strictement séquentiel sous une horloge globale unique `@t_k`, un seul locuteur s'exécute à la fois. La métaphore adaptée est donc celle de **coroutines** (vues locales de type TLS sur un Tableau Noir partagé), et non de threads parallèles.

Chaque coroutine possède sa propre paire constante `(me, you)` pointant vers les **nœuds** `p1` et `p2` du Tableau Noir (jamais vers l'objet coroutine lui-même). Cette vue supprime toute mutation artificielle de `($me, $you)` au changement de tour.

| Élément | Portée | Comportement |
| :--- | :--- | :--- |
| **Tableau Noir $\mathcal{U}$ (`han`, `p1`, `p2`, nœuds, arcs, boîtes)** | Partagé | Ajout seul (*append-only*), horodaté par `@t_k`. |
| **`me`, `you`** | Local à la coroutine | Constants en scène dyadique (`C1` : `p1`/`p2` ; `C2` : `p2`/`p1`). |
| **`ctx`** | Partagé (masqué si `$opnmy`) | Vaut `han` ou `ctx_k` du `$opn` actif. |
| **`topic` (`$t`)** | **Partagé** | Unique foyer d'attention commun aux interlocuteurs (évite de suivre deux projecteurs en parallèle). |
| **`$l1`–`$l3`, piles `($oth, $prv)`, questions `$wh` ouvertes, `$acc`** | Partagés | Assurent la continuité référentielle et dialogique inter-tours. |

*Périmètre actuel :* le cas traité ici est **`$you` au singulier** en dialogue dyadique ($N = 2$). Le pluriel de `$you` et les scènes à $N \ge 3$ sont reportés.

### 3.2. Généralité de l'ancrage automatique selon le nombre de locuteurs

| Configuration | `$me` dans `C_k` | `$you` dans `C_k` | Ancrage auto (`Auto{} → C_k.me`) |
| :--- | :--- | :--- | :--- |
| **$N = 1$ (monologue / récit)** | Constant (`p1`) | Absent ou générique | Opérationnel (`$ata` / `$ate` = narrateur) |
| **$N = 2$ (dialogue dyadique)** | Constant (`p1` ou `p2`) | Constant (`p2` ou `p1`) | Opérationnel par défaut |
| **$N \ge 3$ (multi-locuteurs)** | Constant (`p_k`) | Variable (résolu via $E_{\text{corp}}$ ou `$abo $you <nom>`) | Opérationnel (`C_k.me` reste unique à `@t_k`) |

Ce qui est spécifique à $N = 2$ (singulier), c'est la **constance statique de `you`** par complémentarité ; la résolution `Auto{} → active_coroutine.me` fonctionne, elle, pour tout $N \ge 1$.

### 3.3. Suppression d'`abo_actif` et type `TopicState`

Dans l'ancienne spécification, `abo_actif` ne servait qu'à maintenir l'asymétrie initiale (`$t = $me`, mais `$z → $ctx`). Avec le retour à l'ancrage automatique par `$abo $me` (Option A) et la règle **Z2** sur `$z` (section 5.2), **`abo_actif` disparaît complètement** : un unique registre partagé `topic` suffit.

```cpp
// Tableau Noir partagé (ancres internes invisibles hors syntaxe P) : han, p1, p2

struct Auto {};
struct Suspect {};
using TopicState = std::variant<Auto, Suspect, NodeId>;

// État partagé de la VM :
TopicState topic = Auto{};
NodeId     ctx   = han;      // han ou ctx_k du $opn actif
// + l1, l2, l3, piles LIFO ($oth, $prv), questions $wh ouvertes, accumulateur $acc

// Coroutines (une par interlocuteur sur la scène à 2) :
struct SpeakerCoroutine {
    const NodeId me;         // C1 : p1 | C2 : p2 (immuables hors $opnmy)
    const NodeId you;        // C1 : p2 | C2 : p1 (immuables hors $opnmy)
};
```

### 3.4. Transitions et lectures de `topic` (Option A + Option 2 retenues)

| Événement / instruction | Effet sur `topic` | Justification |
| :--- | :--- | :--- |
| **Démarrage ($t_0$)** | `topic = Auto{}` | Ancrage automatique actif par défaut. |
| **Lecture de `$t` (`$t`, `$at`, `$ata`, `$ate`)** | `Auto{}` → `active_coroutine.me`<br>`NodeId(r_k)` → `r_k`<br>`Suspect{}` → **erreur en lecture** | Zéro mutation au changement de tour ; garde-fou actif après raté. |
| **`$abo $me [$e]` *(strictement nu)*** | `topic ← Auto{}` | Réactive immédiatement l'ancrage automatique (casse le ping-pong `$abo $me` inter-tours) et sort proprement de `Suspect{}`. |
| **`$abo $me <qual...>` ou `$abo $me $l_i`** *(non nu)* | `topic ← NodeId(active_coroutine.me)` | Verrouille explicitement le thème sur l'individu locuteur sans réactiver `Auto{}`. |
| **`$abo <X>` *(autre que `$me` nu)*** | `topic ← NodeId(r_k)` | Verrouille le thème partagé sur la racine `r_k`. |
| **`$abo $ctx`** | `topic ← NodeId(ctx)` | Retrouve son rôle propre (et rare) de verrouillage explicite sur la scène courante. |
| **`$abo ... $fix` *(Option 2)*** | `topic ← Suspect{}` | Refuse tout repli silencieux vers `Auto{}` (évite le paradoxe d'`$abo $me $fix` qui exécuterait ce que `$fix` annule). Un `$abo correction` ou `$abo $me` valide en sort. |

---

## 4. Précisions sur `suspect` et sur la portée de `($oth, $prv)`

### 4.1. Nécessité de `suspect` sur les registres mutables vs redondance sur la pile LIFO
La règle formelle exacte sur un registre mutable `r` est :

$$\text{suspect}(r) \iff \text{is\_slip}(\text{dernière\_écriture}(r))$$

et **non** $\text{is\_slip}(\text{cible}(r))$. Un simple test `is_slip` sur la cible échouerait dès qu'une unité annulée par `$fix` réécrit un registre avec une cible ancienne valide ou une ancre permanente :
1. **`$abo $me $fix`** : on ne peut pas marquer `p1`/`p2` comme `slip`, mais l'écriture dans `topic` est annulée.
2. **`$sv homme $l1 $a dormir $e` puis `$abo $l1 $l2 $fix`** : le nœud `homme` reste valide, mais la copie vers `$l2` et `$t` a eu lieu dans un bloc `slip`.
3. **`$abo homme $fix`** (quand `homme` existait déjà) : le nœud reste valide, mais `topic` doit basculer à `Suspect{}`.
4. **Promesse `$new $l_i` résolue par copie d'un ancien nœud valide** dans un bloc annulé par `$fix` : seule la *résolution* est invalide.

En pratique, poser un drapeau binaire `suspect` sur chaque registre mutable (`$l1`–`$l3`, promesses `$new`, et l'état `Suspect{}` de `TopicState`) reste le moyen le plus simple d'éviter de journaliser l'historique de toutes les affectations.

*Exception — pile LIFO `($oth, $prv)` :* comme la pile n'est affectée qu'en cas de *création* (`auto-push` ou `$oth`), et que tout nœud créé dans une unité annulée porte déjà `slip`, un drapeau `suspect` distinct sur le sommet de pile y est **redondant**. Il suffit de tester `is_slip(nœud)` à la lecture (une simple *lecture* dans une phrase `slip` laisse le sommet valide).

### 4.2. Arbitrages de portée sur `($oth, $prv)` (issus du débrief de la boulangerie)
* **Extension validée à `$set`, `$seq`, `$agg` et `$ans` :**
  * Dans `$set`, `$seq` et `$agg`, seuls les **membres lexicaux `<item_k>`** accèdent à la pile (jamais la boîte agrégat elle-même, ni le lexème `<type>` dans `$agg <type> $a ... $e`).
  * Dans **`$ans`**, les lexèmes têtes accèdent à la pile (les réponses courtes `oui`/`non` peuvent s'empiler à blanc sans nuisance tant qu'elles restent à leur rôle).
* **Unités de mesure (`euro`, `gramme`, `mètre`…) :** conservées dans le cache LIFO (maintien strict de l'aveuglement lexical de la VM sur $W = P \sqcup L$ : après `$vso coûter $ata euro 6 $e $fix`, dire `$oth euro 5` reste la forme canonique).
* **Clarification sur les verbes :** l'exclusion formulée en section 2.2.1 vise le **slot verbal** des constructeurs `$v`–`$isvo`, et non un lexème verbal nu placé en tête de `$abo` (la VM ignore les classes de $L$ et empile mécaniquement la tête sans effet tant qu'elle n'est pas rappelée comme actant).
* **En-tête d'`$opnmy` :** reporté au chantier dédié à `$opnmy`.

---

## 5. Minimalisme des arcs : zéro arc pour `$v`, Option Z2 pour `$z`

**Critère retenu :** ne tracer un arc grammatical que s'il apporte une information non redondante avec l'emboîtement des boîtes ou active un contrôle utile.

### 5.1. Prédicats avalents `$v <verbe> $e` : zéro arc actanciel
* L'ancien arc `subj → *$ctx` est **supprimé** : comme `$v` ne peut jamais cibler un autre contexte que son contexte englobant actif, cet arc n'apportait aucune information de plus que l'inclusion `g_k ⊂ ctx_k`.
* Fidèle à la notion tesniérienne de verbe avalent (**pas de faux sujet**), `$v <verbe> $e` produit une boîte typée `v` contenant le nœud `v1(<verbe>)` (et ses éventuels `qual`), avec **0 arc actanciel**.
* Distinctions structurales préservées : face à `$sv` (0 vs 1 arc `subj`) et face à `$z` (boîte `v` qualifiable, `$e`, `$esto` vs boîte `z` auto-close, non qualifiable).

### 5.2. Actes formulaires `$z <lexème>` : Option Z2 (arc conditionnel tolérant)
* En mode `Auto{}` **ou** `Suspect{}` : **0 arc émis, aucune erreur** (la boîte `g_k : z { n_j(<lexème>) }` suffit à indiquer que les arguments sont résolus hors grammaire, par $E_{\text{sem}}$ et $E_{\text{corp}}$).
* En mode `NodeId(r_k)` (un `$abo` explicite est actif) : **1 arc `about → r_k`**, figé à `@t_k` (capture réellement la cible visée avant tout déplacement ultérieur de `topic`, ce que l'emboîtement ne sait pas encoder).

```cpp
// Règle Z2 sur $z <lexème> :
if (auto* r = std::get_if<NodeId>(&topic)) {
    emit_arc(g_k, "about", *r, now);
}
// Si topic vaut Auto{} ou Suspect{} : 0 arc émis, aucune erreur.
```

Cette tolérance sur `Suspect{}` rend fluide la parole spontanée dans une suite typique telle que `$abo X $fix $z pardon $abo correction` : `$z pardon` s'exécute sans bloquer, tandis que `$t` reste protégé par `Suspect{}` jusqu'à `$abo correction` (ou `$abo $me`).

---

## 6. Vérification rapide sur le dialogue de la boulangerie

*(Réplique 3 omise ici car `$opnmy` reste un chantier ouvert.)*

* **R1 — `C1` (`topic = Auto{}`) :**
  ```text
  $z bonjour
  $vso vouloir $ata gâteau $fix
  $vso vouloir $ata baguette cuite bien $set $oth baguette blanche $e
  ```
  `$z bonjour` : 0 arc. `$ata` = `p1`. Grâce à l'extension de `($oth, $prv)` aux membres de `$set`, la commande tient en **11 mots** (contre 14 en deux phrases) et construit `baguette = [b1, b2]`.
* **R2 — `C2` (`topic = Auto{}`) :**
  `$z bonjour` (0 arc) ; `$vso avoir non $ata $prv baguette $e` (`$ata` = `p2` automatiquement, **zéro mutation de `($me, $you)`**).
* **R4 — `C2` :**
  `$abo baguette $set $prv croissant $l1` → `topic = NodeId(agg1)` ; `$vso coûter $ata euro 6 $e $fix` → `e1` marqué `slip` ; `$vso coûter $ata $oth euro 5 $e` (`$oth` requis pour contourner `e1`).
* **R5 — `C1` (16 mots au total, sans immobiliser `$l2`) :**
  ```text
  $ans carte $e
  $abo $me
  $vsoi donner $ata carte $a $you $e
  $z merci $post beaucoup
  ```
  `$ans carte $e` empile `carte` (réutilisable sans locus `$l2`) ; `$abo $me` nu réactive **`topic = Auto{}`** ; `$ata` = `p1`, `$you` = `p2` ; `$z merci $post beaucoup` émet **0 arc** (ne rattache plus le remerciement au client lui-même).
* **R6 — `C2` (13 mots, sans `$abo $me` à payer) :**
  ```text
  $vsoi donner $ata $l1 $a $you $e
  $abo $you
  $z merci
  $z au-revoir
  ```
  `topic` étant déjà à `Auto{}`, `$ata` vaut `p2` gratuitement et `$you` vaut `p1` ; `$abo$you` verrouille ensuite `topic = NodeId(p1)` pour orienter `about → p1` sur les deux formules finales. *(Sans `$abo$you`, ces deux `$z` émettraient simplement 0 arc — 11 mots au total — avec résolution par $E_{\text{corp}}$.)*  ---  ## 7. Points ouverts et future intégration documentaire  ### 7.1. Chantiers encore à trancher avant implémentation de la VM 1. **`$opnmy` :**
   * accès de l'en-tête (`<loc>`, `<all>`) à la pile LIFO `($oth,$prv)` ;
   * sauvegarde/restauration de `topic` (`TopicState`) et `ctx` à l'ouverture et à `$cls` ; * comportement de `$fix $ctx <clé>` sur un `$opnmy` ouvert : `topic ← Suspect{}` (strict, aligné sur Option 2) vs restauration du `topic` parent (comme `$cls`). 2. **`$you` pluriel et scènes à $N \ge 3$ locuteurs :** mise à jour dynamique de `C_k.you` (via $E_{\text{corp}}$ ou `$abo$you <nom>`).
3. **Point d'attache exact de l'arc `about` sur `$z` (mode `NodeId`) :** boîte `g_k` (convention actuelle de `2.3.5.b`) ou nœud interne `n_j(<lexème>)` (symétrique de `$v`).
4. **Arc d'`$ins` vers `*$ctx` :** réévaluer selon le même critère d'apport d'information que pour `$v` (l'emboîtement `ins ⊂ ctx_k` étant déjà tracé).  ### 7.2. Sections de `nuudiri--interpretation-en-graphes-de-la-syntaxe_8.md` impactées (pour intégration ultérieure) * **`1.1` :** constantes `han`, `p1`, `p2` ; coroutines ; suppression d'`abo_actif` ; `TopicState` ; invariant pointeurs → nœuds/boîtes ; règle `suspect(r) ⇔ is_slip(dernière_écriture(r))`. * **`2.1.1`, `2.1.1.a`, `2.3.3`, `2.4.2`, `3.3.b` :** suppression de l'arc `subj → $ctx` sur `$v` (texte, tableaux, diagrammes Mermaid). * **`2.2.1` :** extension aux membres `<item_k>` de `$set`/`$seq`/`$agg` (hors `<type>`) et à `$ans` ; précision sur le slot verbal vs `$abo <verbe>` ; suppression du drapeau `suspect` redondant sur la pile LIFO.
* **`2.3.1` :** terme *ancrage automatique*, `TopicState`, `$abo$me [$e]` nu vs qualifié/`$l_i`, rôle d'`$abo$ctx`, `$abo ...$fix` → `Suspect{}`, retrait d'`abo_actif`.
* **`2.3.5.b` et `2.3.5.e` :** règle Z2 (0 arc sur `Auto{}`/`Suspect{}`, 1 arc `about → r_k` sur `NodeId(r_k)`) et mise à jour des diagrammes d'exemples.
* **`2.3.6` :** précision `suspect(r) ⇔ is_slip(dernière_écriture(r))`, comportement non bloquant de `$z` sur `Suspect{}` et cas ouvert de `$fix $ctx` sur `$opnmy`.
* *Note d'organisation :* le mémo de syntaxe prenant de l'ampleur, envisager ultérieurement son découpage en plusieurs fichiers Markdown (syntaxe de surface / modèle formel de la VM / patrons & applications / dialogues de test).