# Nuudiri : enchâssements, connexions linéaires et `$opnmy` en position de queue

> *Statut : Nouveau mémo autonome de conception — pose le cadre typologique des enchâssements, affine les principes directeurs du Nuudiri et consigne les règles d'`$opnmy` anonyme en position de queue. Complète `nuudiri--discours-rapporte-opn-opnmy.md` (conservé pour les citations différées/nommées) sans l'écraser.*

> **Licence :** Nuudiri, une langue construite. Copyright (C) 2015-2026 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) — Licence Creative Commons BY-NC-SA. ![](../pictures/CC-BY-NC-SA.png)

---

## 1. Préambule : panorama des classifications linguistiques

Limiter « les enchâssements » sans distinguer leur forme mélange deux phénomènes cognitivement très différents : interrompre une phrase `A` pour y glisser `B` (`A1 [B] A2`), et prolonger une phrase `A` déjà sémantiquement close par `B` (`A - B`). Les linguistes séparent généralement ce domaine selon deux axes complémentaires.

### 1.1. Axe géométrique et psycholinguistique (profondeur de pile)

Dans la lignée de Miller et Chomsky (1963), le coût en mémoire de travail dépend d'abord de la **topologie du branchement** :

| Topologie | Schéma | Exemple français | Coût cognitif / pile |
| :--- | :--- | :--- | :--- |
| **Enchâssement central** (*center-embedding*) | `A1 [B] A2` | *« Le rat **[que le chat poursuit]** court. »* | Pile active en $O(n)$ : sature typiquement dès 2 niveaux |
| **Branchement droit** (*right-branching*) | `A - B` | *« Le pouvoir reconnaîtra **que [une implication offre…]** »* | **Récursion de queue** : attente sémantique en $O(1)$ |
| **Branchement gauche** (*left-branching*) | `B - A` | Rare en français ; courant en japonais/turc (*« [B] dit-il »*) | Modéré (souvent plus exigeant que le droit sur de longs blocs) |

* **Extraposition :** les langues naturelles déplacent souvent une relative ou une complétive lourde vers la fin afin de convertir un `A1 [B] A2` en `A - B`.
* **Lecture immédiate sur les constructeurs du Nuudiri :**
  * `$svoi fille $me $a dire $a [B] $a $me $e` est un **enchâssement central** (`$a $me` reste suspendu après `[B]`).
  * `$isvo $me $a fille $me $a dire $a [B] $e` est un **branchement droit** (rien de sémantique de `A` ne subsiste après `[B]`, uniquement la clôture).

### 1.2. Axe typologique et fonctionnel (gradient d'intégration)

Sur le plan fonctionnel, ces connexions `A - B` ne sont souvent **pas** classées comme des enchâssements au sens strict. Les typologues (Lehmann, 1988 ; Foley & Van Valin, 1984) décrivent un continuum :

* **Parataxe :** deux clauses `A` et `B` syntaxiquement autonomes, simplement juxtaposées (`[A] [B]`).
* **Hypotaxe :** `B` dépend de `A` pour son cadrage (temps, condition, cause) sans occuper un slot argumental interne à un syntagme de `A`.
* **Cosubordination** (Foley & Van Valin) : notion très proche de la « connexion `A - B` » — enchaînement linéaire non emboîté de clauses partageant un même opérateur de cadre (ici un cadre énonciatif).
* **Enchâssement strict** (*embedding*) : `B` remplit littéralement une place argumentale interne à `A`.

Concernant le **discours direct**, de nombreux typologues (par ex. Güldemann, 2008) l'analysent comme une **construction quotative** — un cadre introducteur `A` juxtaposé à une démonstration autonome `B` — ce qui explique que `B` conserve librement ses propres `$me`, `$you`, questions, ordres et actes `$z`.

---

## 2. Principes directeurs affinés du Nuudiri

### 2.1. Les deux principes fondateurs et l'arbitrage architectural

1. **Principe 1 — Précision et traçabilité des référents :** la syntaxe et la Machine Virtuelle (VM) assurent des liens référentiels vérifiables sur le Tableau Noir, sans repli silencieux mensonger.
2. **Principe 2 — Langue parlée (englang praticable après apprentissage) :** maintenir la charge articulatoire et la mémoire de travail dans des limites raisonnables en assumant un squelette volontairement original :
   * orthogonalité entre particules (`P`) et lexèmes (`L`), avec aveuglement lexical de la VM ;
   * constructeurs d'arité et d'ordre en tête (`$v`–`$isvo`, plafond de 4 places `S, V, O, I`) ;
   * séparateur `$a`, clôtures `$e` / `$cls`, et macros centrées sur `$t` (`$at`, `$ata`, `$ate`).

### 2.2. Règle révisée sur les enchâssements

Plutôt que d'interdire indistinctement toute dépendance entre clauses, le principe anti-enchâssement est raffiné en trois étages :

| Configuration | Statut en Nuudiri | Mécanisme privilégié |
| :--- | :--- | :--- |
| **Enchâssement central** (`A1 [B] A2`) | **Découragé / évité en ligne** | Réordonner en `A - B` (`$isvo`, `$pre`) ou externaliser via `$new $l1` / `$new $ctx <clé>`. |
| **Connexion en queue** (`A - B`, branchement droit / quotative) | **Autorisée comme forme courante** | **`$opnmy` anonyme en dernier slot** (discours direct immédiat) ou `$new $l1 … $esto $l1` (discours indirect court). |
| **Juxtaposition plate / différée** (`[A] … [B]`) | **Autorisée pour tout écartement** | **`$new $ctx <clé>` nu + `$opnmy <clé>` / `$opn <clé>`** (sur le modèle cataphorique déjà illustré, à une autre échelle de projet, par *toki pona*). |

### 2.3. Distinction coût VM vs coût cognitif humain

Un `SavedFrame` interne ou un nœud anonyme `ctx_k` ne coûte pratiquement rien à la machine. Ce qui pèse réellement sur un locuteur humain, c'est :
1. le nombre de **mots d'échafaudage sans charge sémantique** (ex. répéter trois fois `mot`, deux fois `fille` et `$me`) ;
2. le nombre de **variables et de cadres ouverts** simultanément à maintenir en mémoire de travail.

---

## 3. Règles formelles : `$opnmy` anonyme en position de queue (`A - B`)

### 3.1. Déclenchement et syntaxe

Placé dans le **dernier slot actanciel** d'une proposition `A` (typiquement l'objet de `$isvo`, `$svo` ou `$vso`), le jeton **`$opnmy` sans clé lexicale** bascule en mode connexion linéaire `A - B` :
* aucun `$e` mort ne ferme `A` avant d'ouvrir la citation ;
* aucune clé n'est déclarée ni répétée ;
* `A.last_slot ← ctx_k` (boîte anonyme créée à la volée, non ciblable par locus `$l1`–`$l3`).

### 3.2. Automate LL(1) sur le jeton suivant `$opnmy`

Un seul jeton d'avance après `$opnmy` (en fin de slot de `A`) détermine l'un des trois comportements :

| Jeton suivant `$opnmy` | Régime | Effet VM exact |
| :--- | :--- | :--- |
| **`$fix`** *(immédiat)* | **Avortement sec** | **Aucun `SavedFrame` empilé**, aucun `ctx_k` actif : annule immédiatement l'ouverture et marque `A` en `slip`. |
| **Particule ouvrante d'énoncé** (`$v`–`$isvo`, `$z`, `$abo`, `$pre`, `$ans`, `$opn`, `$opnmy`, `$cls`, `$ins`) | **Héritage structurel** (`S → me, I → you`) | Empile `SavedFrame(me, you, ctx, topic, true)` ; fixe `me ← A.subj`, `you ← A.iobj` (ou `Undefined` si `A` n'a pas de slot `I`), `topic ← Auto{}` ; rattache `ctx_k` au dernier slot de `A`. |
| **Référent** (`L`, `$me`, `$you`, `$t`, `$l1`–`$l3`, `$oth`, `$prv`, `$lst`) | **Surcharge explicite** (`spk [$a addr]`) | Désactive l'héritage `S`/`I` ; lit `<spk>` (qualifiable), puis éventuellement `$a <addr>` (sinon `you ← Undefined`) jusqu'à la première ouvrante ; empile `SavedFrame` et installe `me = spk`, `you = addr`, `topic ← Auto{}`. |

> **Principe d'aveuglement lexical préservé :** la VM ignore totalement si le verbe de `A` signifie *dire*, *murmurer* ou *lire*. L'héritage repose uniquement sur la position structurelle (`A.subj`, `A.iobj`). En cas d'inversion pragmatique (ex. *« J'ai lu un message de Léa à Marc »*), c'est au locuteur de fournir `<spk> [$a <addr>]` en surcharge explicite.

### 3.3. Clôture par `$cls` nu

Un **`$cls` sans clé** ferme la boîte anonyme `ctx_k` active, dépile et restaure intégralement `(me, you, ctx, topic)` depuis `SavedFrame`, et **referme simultanément la boîte parente `A`** (aucun `$e` supplémentaire derrière `$cls`).

*(Note sur `$fix` à l'intérieur de `ctx_k` : il ne déclenche **pas** de fermeture de `ctx_k`, il marque uniquement la proposition interne fautive en `slip`.)*

### 3.4. Structure de cadre sauvegardé (esquisse VM)

```cpp
struct SavedFrame {
    NodeId                me;
    std::optional<NodeId> you;            // std::nullopt <=> Undefined (pas de slot I ou addr omis)
    NodeId                ctx;
    TopicState            topic;          // std::variant<Auto, Suspect, NodeId>
    bool                  is_enunciative; // true pour $opnmy (nommé ou anonyme), false pour $opn
    bool                  is_tail_inline; // true pour $opnmy anonyme en queue (ferme aussi A)
};
```

### 3.5. Panorama des modes de discours rapporté (coexistence)

| Étage | Usage privilégié | Syntaxe | Mots (*Pierre/Marie*) | Loci |
| :--- | :--- | :--- | :---: | :---: |
| **1. Indirect** | 1 phrase simple, sans *role shift* | `$abo Pierre` / `$vsoi dire $ata $new $l1 $a Marie $e` / `$vsoi donner $ata livre $a Marie $esto $l1` | **18** | 1 |
| **2. Direct `A - B` (héritage)** | Discours direct immédiat, `S = spk`, `I = addr` | `$isvo Marie $a Pierre $a dire $a $opnmy` / `…` / `$cls` | **16** | **0** |
| **3. Direct `A - B` (surcharge)** | Discours direct immédiat, `S/I ≠ spk/addr` | `$vso lire $a $me $a $opnmy Pierre $a Marie` / `…` / `$cls` | **19** | **0** |
| **4. Direct nommé / différé** | Interruption entre annonce et citation, `A1 [B] A2`, imbrication, mode théâtral | `$isvo … $a $new $ctx mot $e` … `$opnmy mot Pierre $a Marie` / `…` / `$cls mot` | **25** | **0** |

* **Précision sur `$quo1` (non retenu) :** un hypothétique marqueur mono-phrase auto-fermant `$quo1` (qui supprimerait `$cls` pour descendre à **15 mots** sur *Pierre/Marie*) n'est **pas** retenu ni ajouté à `P`. Il ne sert que d'étalon théorique : il montre que `$opnmy … $cls` en queue (16 mots) n'ajoute qu'**1 seul mot** (`$cls`) tout en acceptant sans règle spéciale les salutations `$z`, les citations multi-phrases et les réparations `$fix`.
* **Précision sur l'éventuel mode sémantique léger (sans `$opnsrl`) :** pour la forme *nommée* (`$opnmy <clé>`), laisser la porte ouverte à une lecture sans arguments allouant des nœuds internes opaques `(me_k, you_k)` reste une piste compatible (sans ajouter de particule `$opnsrl` à `P`), mais distincte de l'héritage explicite `S → me, I → you` de la forme en queue.

---

## 4. Exemples commentés

### 4.1. Phrase de référence : *« Pierre a dit à Marie : "Je te donne un livre." »*

```text
# Mode retenu : $opnmy en queue (16 mots, 0 locus)
$isvo Marie $a Pierre $a dire $a $opnmy
$vsoi donner $ata livre $a $you $e
$cls

# Avec salutation interne (18 mots — montre pourquoi $cls vaut mieux qu'un $quo1 mono-phrase)
$isvo Marie $a Pierre $a dire $a $opnmy
$z bonjour
$vsoi donner $ata livre $a $you $e
$cls

# Étalon théorique NON RETENU ($quo1 auto-fermant sur 1 phrase : 15 mots, casse sur $z ou $fix)
$isvo Marie $a Pierre $a dire $a $quo1
$vsoi donner $ata livre $a $you $e
```

### 4.2. Extrait boulangerie `R3` (détail complet dans `nuudiri--test-dialogue-boulangerie-v3.md`)

> « Deux — non, trois ! Ma fille m'a dit : "Achète-moi un autre croissant chaud !" Je prends la baguette [blanche]. »

```text
$ans deux $fix
$ans trois $e
$isvo $me $a fille $me $a dire $a $opnmy
$pre ordre $vsoi acheter $a $you $a $oth croissant chaud $ate
$cls
$vso prendre $ata baguette $e
```
Bloc citation : **21 mots** (contre **30** avec `$new $ctx mot` + `$opnmy mot fille $a $me ... $cls mot`) ; réplique `R3` : **32 mots** (contre **41**), **0 locus**.

### 4.3. Stress-test complet : *« Rendez-vous à la gare »* (`R1`–`R6`, 147 mots, 0 locus)

État initial : `ctx = han`, `p1` et `p2` ont chacun `topic = Auto{}`.

```text
# R1 (p1) — « Salut ! Léa m'a dit hier : "Bonjour ! Achète un billet — non, un billet rouge ! Je t'attends !" » (42 mots : 33 utiles, 9 ratés)
$z salut
$pre temps $a hier $isvo $me $a Léa $a dire $a $opnmy
$z bonjour
$pre ordre $vso acheter $a $you $a billet $fix
$pre ordre $vso acheter $a $you $a $oth billet rouge $e
$vso attendre $ata $you $e
$cls

# R2 (p2) — « Ok. À propos du billet rouge : Marc a murmuré : "Je pars !" Je l'ai acheté. » (19 mots)
$z ok
$abo billet
$svo Marc $a murmurer $a $opnmy
$vs partir $ate
$cls
$vso acheter $a $me $ate

# R3 (p1) — « Vraiment ? J'ai lu [un message de] Léa à Marc : "J'attends le train." Je pars ! » (20 mots)
$z vraiment
$vso lire $a $me $a $opnmy Léa $a Marc
$vso attendre $ata train $e
$cls
$vs partir $ate

# R4 (p2) — « Attends ! J'ai écrit une note. As-tu vu Léa ? La note : "Merci ! J'arrive !" » (32 mots)
$abo $me
$z attends
$vso écrire $ata $new $ctx note $e
$pre question $vso voir $a $you $a Léa $e
$opnmy note $me $a Léa
$z merci
$vs arriver $ate
$cls note

# R5 (p1) — « Oui ! Marc m'a dit — non, j'ai dit à Léa : "J'ai le billet. Merci !" » (28 mots : 19 utiles, 9 ratés)
$ans oui $e
$isvo $me $a Marc $a dire $a $opnmy $fix
$isvo Léa $a $me $a dire $a $opnmy
$vso avoir $ata billet $e
$z merci
$cls

# R6 (p2) — « Super, merci, au revoir ! » (6 mots)
$z super
$z merci
$z au-revoir
```

**Points vérifiés par cette trace :**
* **R1 :** `$pre temps$a hier` reste en tête pour préserver la position finale d'`$opnmy`. Le `$fix` interne n'annule que la première demande de billet, pas `ctx_1`. * **R2 :** `$svo` n'a pas de slot `I` → `you = Undefined` (aucune fuite vers `p1`) ; `$opnmy` remet `topic` à `Auto{}` (`Marc` part), puis `$cls` restaure `topic = billet_2` pour `$vso acheter$a $me$ate`.
* **R3 :** le référent `Léa` après `$opnmy` déclenche la surcharge explicite (`me = Léa`, `you = Marc`) et inhibe l'héritage de `p1`. * **R4 :** `$abo $me` réactive `Auto{}` (sinon `$z attends` pointerait vers `billet_2`). L'interruption par la question justifie le retour à `$new$ctx note` + `$opnmy note ...$cls note`.
* **R5 :** `$opnmy$fix` avorte l'ouverture **avant** d'empiler un `SavedFrame` et marque la proposition `$isvo` fautive en `slip`. * **Total :** `42 + 19 + 20 + 32 + 28 + 6` = **147 mots** (129 utiles, 18 ratés), profondeur maximale de pile = **1**, **0 locus**.  ---  ## 5. Limites, garde-fous et points restant à trancher  ### 5.1. Discipline pragmatique et compromis assumés  * **Position strictement finale :** un `$post` placé derrière `A` (ex. *« Ma fille m'a dit **hier** : … »*) ou un ordre `$svoi` rompt la topologie `A - B`. Il faut placer les circonstants en `$pre` devant `A`, ou basculer vers `$new$ctx <clé>`.
* **Risque d'oubli d'un `$cls` anonyme à l'oral :** sans clé de contrôle, avaler `$cls` laisserait la suite du tour dans la voix citée. Ce risque reste limité tant qu'on n'empile qu'un seul niveau ; au-delà, le couple nommé `$new$ctx <clé>` / `$cls <clé>` joue le rôle de ceinture de sécurité. * **Frontière sémantique de l'héritage :** c'est au locuteur d'utiliser la surcharge explicite dès que `A.subj` et `A.iobj` ne correspondent pas au locuteur et à l'allocutaire.  ### 5.2. Cas ouverts à formaliser ultérieurement  1. **Possessif `fille $me` / `$you` :** vérifier formellement l'admission de `$me` et `$you` en qualificatif nominal `qual` (étiquette d'arc exacte et interaction avec `($oth, $prv)`). 2. **Noms propres déjà instanciés (`Léa`, `Marc`) :** confirmer leur règle de résolution à l'existant dans l'en-tête d'`$opnmy` (surcharge) et dans les slots actanciels, par rapport à `($oth,$prv)`.
3. **Surcharge sans `$a <addr>`** (ex. `$vso lire $a$me $a$opnmy Léa $vso ...`) : confirmer l'état `you = Undefined` (identique à `$svo` sans slot `I`).
4. **Avortement / réparation sur `$opnmy` ouvert (`$fix $ctx`) :** trancher entre restauration forcée de `(me, you, ctx)` du cadre parent + `topic ← Suspect{}`, ou marquage `suspect` sur ces registres ; préciser aussi le comportement de `$fix` sur `$cls` ou sur une promesse `$new $ctx`. 5. **Cohérence des cas résiduels de la forme nommée :** `$opn` appelé sur une promesse `$new$ctx`, promesse jamais ouverte, réutilisation de la même clé lexicale, et portée d'une promesse entre contextes imbriqués.
6. **Généralisations reportées :** citations imbriquées (profondeur ≥ 2), `$you` pluriel et scènes à $N \ge 3$ locuteurs, redondance éventuelle de l'arc `$ins → *$ctx`, point d'attache exact de `about` sur `$z` en mode `NodeId`, et découpage du mémo de syntaxe global.