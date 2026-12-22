# Nuudiri : discours rapporté, promesse `$new $ctx`, `$opn` et `$opnmy`

> *Statut : Mémo autonome de chantier / proposition retenue à ce stade — non encore intégré à `nuudiri--interpretation-en-graphes-de-la-syntaxe` ni à `nuudiri--notes-vm-coroutines-ancrage.md`.*

Ce document consigne la meilleure architecture retenue à l'issue du chantier sur le discours rapporté : ajout de la promesse nue `$new $ctx <clé>`, clé lexicale stricte d'un seul mot, maintien du couple `$opn` / `$opnmy`, exemples chiffrés, historique des pistes écartées et liste des cas restants à trancher.

> **Licence :** Nuudiri, une langue construite. Copyright (C) 2015-2026 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) — Licence Creative Commons BY-NC-SA. ![](../pictures/CC-BY-NC-SA.png)

---

## 1. Point de départ et contrainte d'oralité

L'ancien patron de discours rapporté (section `3.4.a` : *citation d'abord, verbe introducteur ensuite*) posait deux frictions à l'oral :
1. **Ordre contre-intuitif :** obligation d'énoncer la citation avant de préciser qui parle à qui (`$opnmy parole Pierre $l1 $a Marie $l2 ... $cls parole $svoi $l1 $a dire $a $lst $ctx parole $a $l2 $e`).
2. **Asymétrie des promesses :** les loci `$l1`–`$l3` disposaient de leur cataphore (`$new $l_i`), mais les boîtes de contexte `$ctx <clé>` n'avaient pas d'équivalent pour annoncer un propos ou un récit avant de l'ouvrir.

L'objectif du chantier est de permettre l'ordre naturel **« locuteur d'abord »** (ex. *« Pierre a dit à Marie : "Je te donne un livre." »*) sans surcharger la VM de tampons cachés de pré-capture, sans heurter la syntaxe du possessif (`fille $me`) et sans dégrader la lisibilité à l'écoute.

---

## 2. Proposition retenue : `$new $ctx <clé>` nu + maintien d'`$opnmy`

### 2.1. Cinq principes stabilisés

1. **`$new $ctx <clé>` comme promesse nue (sans paramètres) :** annonce une boîte de contexte `ctx_k` nommée par `<clé>`, sans déclarer `spk` ni `addr` à l'intérieur de la phrase introductive. Cela reste symétrique de `$new $l_i`, évite toute pré-capture cachée et élimine tout conflit avec le séparateur `$a` dans `$svoi`. Fonctionne aussi pour un cadre événementiel (*« J'ai fait ce rêve : … »*).
2. **Clé de contexte stricte = un seul lexème :** dans `$new $ctx <clé>`, `$opn <clé>`, `$opnmy <clé>`, `$cls <clé>` et `$lst $ctx <clé>`, `<clé>` est strictement un lexème unique (non qualifié).
3. **Boîte non ciblable par locus :** la boîte de contexte elle-même n'est pas épinglable dans `$l1`–`$l3` (elle se rappelle exclusivement via `$lst $ctx <clé>`). En revanche, `<spk>` et `<addr>` dans l'en-tête d'`$opnmy` restent des référents ordinaires : qualifiables, compatibles avec la pile `($oth, $prv)` et, au besoin, épinglables ou rappelables via `$l1`–`$l3` (ex. `$opnmy mot fille $l1 $a $me` ou `$opnmy mot $l1 $a $me`).
4. **Maintien explicite d'`$opn` et d'`$opnmy` :** même si la clé lexicale est un seul mot (ce qui aurait rendu techniquement possible un `$opn` à arité variable), le couple est conservé pour fournir un **signal sonore immédiat dès le premier mot** entre cadre événementiel (`$opn`) et *role shift* (`$opnmy`), et éviter qu'un lapsus après `$opn` ne bascule involontairement de voix.
5. **Double usage naturel :** l'ouverture `$opnmy <clé> <spk> [$a <addr>]` fonctionne aussi bien **après** une promesse `$new $ctx <clé>` (*locuteur d'abord*) que **sans** promesse préalable (*citation d'abord / mode théâtral*).

### 2.2. Résumé des formes syntaxiques

| Instruction | Rôle | Effet VM principal |
| :--- | :--- | :--- |
| **`$new $ctx <clé>`** | Promesse nue d'un contexte (à ouvrir plus tard) | Alloue une boîte promise `ctx_k` indexée par `<clé>` (sans modifier `me`, `you`, `ctx` ni `topic`). |
| **`$opn <clé>`** | Ouverture d'un cadre événementiel | Résout la promesse `<clé>` (ou alloue une nouvelle boîte) et déplace `ctx ← ctx_k` sans *role shift*. Pose `is_enunciative = false`. |
| **`$opnmy <clé> <spk> [$a <addr>]`** | Ouverture d'un cadre énonciatif (*role shift*) | Résout la promesse `<clé>` (ou alloue une nouvelle boîte), empile le cadre parent `(me, you, ctx, topic)`, installe `me = spk`, `you = addr` (cas d'omission à fixer, voir §5), bascule `topic ← Auto{}` et pose `is_enunciative = true`. |
| **`$cls <clé>`** | Clôture du contexte actif | Ferme `ctx_k` ; si `is_enunciative == true`, dépile et restaure intégralement `(me, you, ctx, topic)` du cadre parent. |
| **`$lst $ctx <clé>`** | Rappel d'une boîte de contexte | Renvoie la boîte `ctx_k` associée à `<clé>` (rappel par clé, hors loci). |

### 2.3. Frontière de l'en-tête d'`$opnmy` (sans `$e`)

Dans `$opnmy <clé> <spk> [$a <addr>]`, il n'y a pas de marqueur `$e` pour fermer l'en-tête :
* `<spk>` (référent qualifiable) commence immédiatement après `<clé>` ;
* si le séparateur `$a` apparaît, il introduit `<addr>` (référent qualifiable) ;
* la lecture de l'en-tête s'arrête dès que le parseur rencontre une **particule ouvrante d'énoncé ou de contrôle** (`$v`–`$isvo`, `$z`, `$abo`, `$pre`, `$ans`, `$opn`, `$opnmy`, `$cls`, `$ins`, `$fix`).

*(Un `$me` ou `$you` placé derrière un nom avant cette frontière — comme dans `$opnmy mot fille $me $a $me` — n'est donc pas une particule ouvrante et reste interprété en qualificatif nominal, sous réserve de la vérification du possessif notée en §5.5.)*

### 2.4. Esquisse de cadre sauvegardé côté VM

*(Prolongement des structures définies dans `nuudiri--notes-vm-coroutines-ancrage.md`.)*

```cpp
struct SavedFrame {
    NodeId     me;
    NodeId     you;             // à typer std::optional<NodeId> ou état Undefined si addr omis
    NodeId     ctx;
    TopicState topic;           // std::variant<Auto, Suspect, NodeId>
    bool       is_enunciative;  // true pour $opnmy, false pour $opn
};
```

> **Note de lisibilité :** le choix idiomatique de la clé lexicale (`mot`, `parole`, `cri`, `ordre`, `lettre` vs `rêve`, `scène`, `souvenir`) complète le signal `$opnmy` / `$opn` côté humain, tout en laissant la VM strictement aveugle au sens des lexèmes de $L$.

---

## 3. Pistes explorées et écartées (mémoire de conception)

| Piste | Forme typique (annonce + ouverture) | Motif d'abandon / statut |
| :--- | :--- | :--- |
| **Ancien `3.4.a`** *(citation d'abord)* | `$opnmy parole Pierre $l1 $a Marie $l2 … $cls parole $svoi $l1 $a dire $a $lst $ctx parole $a $l2 $e` | Toujours valide techniquement (*mode théâtral*), mais contre-intuitif à l'oral comme patron par défaut (27 mots, 2 loci). |
| **Piste B** *(cataphore par `$new $l1` + `$esto $l1`)* | `$isvo Marie $you $a Pierre $me $a dire $a $new $l1 $e` / `$vsoi donner $ata livre $a $you $esto $l1` | `$esto` ne ferme qu'une seule boîte prédicative (pas de multi-phrases ni de `$z`) ; surcharge silencieusement `$new $l1` ; collisions liées à `X $me` / `Y $you`. |
| **Piste C** *(`$new $ctx` nu + balises `X $me` / `Y $you`)* | `$isvo $me $you $a fille $me $a dire $a $new $ctx mot $e` / `$opn mot` | **Invalidée** : collision frontale avec le possessif `fille $me` (donnerait `fille $me $me`), bizarreries `$me $you` / `$me $me` / `$you $you`, proximité `$you Pierre` vs `Pierre $you`, et tampon caché de pré-capture. |
| **`$new $ctx` paramétré** | `$isvo $me $a fille $me $l1 $a dire $a $new $ctx mot $l1 $a $me $e` / `$opn mot` | Lisible et sans pré-capture, mais **conflit sur `$a` dans `$svoi`** (slot `O` suivi du slot `I`), imposant soit un `$e` fermant (double `$e $e` en `$isvo`), soit d'interdire `$new $ctx` hors dernier slot. |
| **`$opn` seul à arité variable (LL(1))** | `$opn mot fille $a $me` *(vs `$opn rêve`)* | Déterministe grâce à la clé d'un seul lexème et même longueur parlée, mais **écartée pour l'instant** : retarde le signal de *role shift* au 3e mot et expose à une bascule involontaire sur lapsus. |
| **`$opn <clé> $a <spk> [$a <addr>]`** | `$opn mot $a fille $a $me` | Perd son intérêt principal une fois la clé fixée à un seul lexème ; ajoute un `$a` à chaque citation. |

---

## 4. Exemples travaillés et bilans de mots

### 4.1. Phrase de référence : *« Pierre a dit à Marie : "Je te donne un livre." »*

* **Avec `$isvo`** (`$new $ctx mot` collé à `$opnmy mot`) — **25 mots, 0 locus** :
  ```text
  $isvo Marie $a Pierre $a dire $a $new $ctx mot $e
  $opnmy mot Pierre $a Marie
  $vsoi donner $ata livre $a $you $e
  $cls mot
  ```
* **Avec `$svoi`** (même longueur, zéro conflit sur `$a`) — **25 mots, 0 locus** :
  ```text
  $svoi Pierre $a dire $a $new $ctx mot $a Marie $e
  $opnmy mot Pierre $a Marie
  $vsoi donner $ata livre $a $you $e
  $cls mot
  ```

| Patron | Mots | Loci | Remarques |
| :--- | :---: | :---: | :--- |
| **Retenu (`$new $ctx` + `$opnmy`)** | **25** | **0** | Locuteur d'abord ; multi-phrases et `$z` ; zéro collision. |
| **Ancien `3.4.a`** *(avec `$l1`, `$l2`)* | 27 | 2 | Citation d'abord. |
| **Ancien `3.4.a` + LIFO** *(sans loci)* | 25 | 0 | Citation d'abord (même coût, ordre inversé). |
| **Discours indirect** *(`$abo Pierre` + `$new $l1` / `$esto $l1`)* | **18** | 1 | Raccourci quotidien pertinent pour **une** phrase simple sans *role shift*. |

*(Décompte du discours indirect : `$abo Pierre` [2] / `$vsoi dire $ata $new $l1 $a Marie $e` [8] / `$vsoi donner $ata livre $a Marie $esto $l1` [8].)*

### 4.2. Boulangerie — Réplique 3 (`C1`)

> « Deux — non, trois ! Ma fille m'a dit : "Achète-moi un autre croissant chaud !" Je prends la baguette [blanche]. »

```text
$ans deux $fix
$ans trois $e
$isvo $me $a fille $me $a dire $a $new $ctx mot $e
$opnmy mot fille $a $me
$pre ordre $vsoi acheter $a $you $a $oth croissant chaud $ate
$cls mot
$vso prendre $ata baguette $e
```

* **Annonce + ouverture :** `12 + 5 = 17 mots`, **0 locus** (grâce à la lecture de `fille` sur la pile `($oth,$prv)`).
* **Réplique 3 complète :** `3 + 3 + 12 + 5 + 11 + 2 + 5` = **41 mots** (**38 utiles**, 3 raté), **0 locus** (contre 39 mots / 1 locus dans la v2 sans le possessif « ma » explicite ; avec `fille $me$l1`, l'ancien patron aurait atteint 40 mots avec 1 locus).
* **Dialogue complet de la boulangerie :** `18 + 28 + 41 + 30 + 16 + 13` = **146 mots** (**132 utiles**, 14 ratés), **0 locus `$l1`–`$l3` de bout en bout**.
* **Version `$svoi` équivalente pour la ligne 3** (12 mots également) : `$svoi fille $me$a dire $a$new $ctx mot$a $me$e`.

---

## 5. Cas restants à régler

### 5.1. Points prioritaires à trancher avant implémentation de la VM

1. **Omission de `$a <addr>` dans `$opnmy`** (ex. *« Pierre a murmuré : … »* → `$opnmy mot Pierre$vs ...`) :
   * ne pas hériter silencieusement du `you` parent (sinon un `$you` dans le monologue viserait l'allocutaire réel) ; * choisir le statut formel de `you` : état **`Undefined`** déclenchant une erreur en lecture (par analogie avec `Suspect{}`), ou autre valeur dédiée. 2. **Interactions avec `$fix` (promesse, en-tête, boîte ouverte) :**
   * **`$new$ctx <clé> ... $fix`** : la boîte promise porte `slip` — confirmer qu'une tentative ultérieure d'`$opn` / `$opnmy` sur cette promesse échoue explicitement (erreur au lieu d'ouvrir une boîte neuve en silence) ; * **`$opnmy <clé> ... $fix`** (avortement pendant l'en-tête) : aucun empilement résiduel de cadre parent, `topic` intact (ou `Suspect{}` si l'état avait commencé à muter) ; * **`$fix $ctx <clé>` sur un `$opnmy` ouvert** : trancher entre (a) **restauration forcée** de `(me, you, ctx)` du cadre parent + `topic ← Suspect{}` (évite de rester coincé dans la voix annulée), ou (b) mise en **`suspect`** de `(me, you, ctx, topic)` jusqu'à réparation explicite.
3. **Mésappariement promesse / ouverture et promesses orphelines :**
   * un `$new$ctx mot` ouvert par **`$opn mot`** (sans `my`) : confirmer s'il s'ouvre en simple cadre événementiel (sans bascule de voix, cohérent et sans magie cachée) ou s'il lève une erreur ;
   * une promesse `$new $ctx <clé>` **jamais ouverte** avant `$cls` du contexte englobant ou fin de dialogue : tolérée (simple boîte non réalisée) ou signalée en avertissement ?
4. **Réutilisation, portée et résolution d'une même `<clé>` lexicale :**
   * si deux citations successives réemploient `mot`, préciser la règle : `$opn` / `$opnmy` consomme la promesse `mot` non ouverte la plus récente selon `@t_k`, et `$lst$ctx mot` renvoie la boîte `mot` la plus récente ;
   * portée d'une promesse `$new $ctx <clé>` créée dans un contexte parent et ouverte dans un contexte enfant (ou inversement) ; * cas de deux contextes **ouverts simultanément** avec la même clé (interdire l'imbrication de clés identiques ou gérer une pile par clé). 5. **Statut grammatical du possessif `fille $me` / `$you` :** * vérifier dans le mémo de syntaxe global si `$me` et `$you` sont formellement admis directement en qualificatif nominal `qual` derrière un nom (et quelle étiquette d'arc exacte est émise sur le Tableau Noir), ou si un opérateur/relais dédié est requis ; * vérifier le comportement de la pile `($oth, $prv)` quand un même lexème est d'abord introduit qualifié (`fille $me`) puis rappelé nu (`fille`) dans l'en-tête d'`$opnmy`. 6. **Régime de `topic` sur `$opn` (événementiel) vs `$opnmy` (énonciatif) :** * confirmer que le bit `is_enunciative` pilote bien `$cls` :
     * sur `$opnmy` (`is_enunciative = true`) : bascule `topic ← Auto{}` à l'entrée, restauration complète de `(me, you, ctx, topic)` à `$cls` (un `$abo` local oublié ne fuit donc pas vers l'extérieur) ; * sur `$opn` (`is_enunciative = false`) : conservation de `topic` à l'entrée et à `$cls` (préserve la continuité d'un `$abo` posé dans un récit/rêve), ou restauration ?
7. **Portée de `($oth,$prv)` et des formes complexes dans l'en-tête d'`$opnmy` :** * confirmer l'accès de `<spk>` et `<addr>` à `($oth, $prv)` (y compris `$oth` / `$prv` juste après un `$fix` dans la phrase introductive) ;
   * vérifier le comportement si `<spk>` ou `<addr>` est un agrégat (`$set`, `$seq`, `$agg`) — notamment en lien avec le futur `$you` pluriel ;
   * confirmer qu'il n'y a aucune ambiguïté de lecture lorsque `<spk>` est qualifié et suivi de `$a <addr>`, ou lorsqu'un locus `$l1` apparaît juste derrière `<spk>` (`$opnmy mot fille$l1 $a$me`).
8. **Règle Z2 sur `$z` à l'intérieur d'`$opnmy` :**
   * vérifier qu'en régime `Auto{}` à l'entrée d'`$opnmy`, un `$z bonjour` ou `$z attention` prononcé par le personnage cité émet bien 0 arc (sans arc vers `spk`), et `about → r_k` uniquement après un `$abo` explicite local.  ### 5.2. Chantiers connexes explicitement reportés  * **Citations imbriquées** (`$opnmy m2` à l'intérieur d'`$opnmy m1`) : non prioritaires à ce stade ; la pile de `SavedFrame` les supporte en principe, mais l'ergonomie orale reste à tester.
* **`$you` pluriel et scènes à $N \ge 3$ locuteurs** (y compris dans un `$opnmy` adressé à un groupe). * **Décisions transverses encore ouvertes du mémo VM :** arc d'`$ins` vers `*$ctx` (redondance avec l'inclusion dans la boîte) et point d'attache exact de `about` sur `$z` en mode `NodeId` (`g_k` vs nœud lexical interne).
* **Réorganisation documentaire :** découpage ultérieur du mémo de syntaxe global devenu volumineux en fichiers séparés (syntaxe de surface / VM / discours rapporté / dialogues de test).

---

## 6. Repères pour l'intégration ultérieure dans les autres mémos

* **`nuudiri--notes-vm-coroutines-ancrage.md` :** ajouter `SavedFrame` (`is_enunciative`) et retirer les points ouverts sur `$opnmy` déjà tranchés (en-tête, maintien d'`$opnmy`, `$new$ctx` nu), en y reportant la liste §5.1 encore ouverte.
* **`nuudiri--interpretation-en-graphes-de-la-syntaxe` :**
  * section `2.3.2` : autoriser `$new$ctx <clé>` (promesse nue, clé lexicale unique, non ciblable par locus) ;
  * section `2.3.5` / `3.4.a` : présenter `$new$ctx` + `$opnmy` comme patron canonique (*locuteur d'abord*), reléguer l'ancien `3.4.a` en variante (*citation d'abord / mode théâtral*), et clarifier le rôle du discours indirect (`$new $l1` / `$esto $l1`) ; * section `2.2.1` : acter l'accès de `<spk>` et `<addr>` dans l'en-tête d'`$opnmy` à la pile `($oth,$prv)` ;
  * section `2.3.6` : documenter `$fix` sur `$new $ctx`, sur l'en-tête d'`$opnmy` et sur `$fix$ctx <clé>`.