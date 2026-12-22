# Nuudiri : test de dialogue — la boulangerie v2 (VM, coroutines, Z2)

> *Statut : Mémo de test — Réépreuve orale et pragmatique avec les nouveaux mécanismes de la VM*

## Contexte et paramètres de la VM

Ce test rejoue le dialogue des 6 répliques chez la boulangère avec l'architecture retenue dans le mémo de conception de la VM :

* **Ancres internes invisibles (hors syntaxe $P$) :** `han` (*Here and Now*), `p1` (Client), `p2` (Boulangère).
* **Coroutines locales (scène dyadique, `$you` singulier) :** `C1` (`me = p1, you = p2`) et `C2` (`me = p2, you = p1`).
* **Thème partagé (`TopicState`) :** `topic = Auto{}` au départ (`Auto{}` → `active_coroutine.me`), sans registre `abo_actif`.
* **Piles LIFO `($oth, $prv)` :** perméables aux membres lexicaux de `$set`, `$seq`, `$agg` (hors `<type>`) et de `$ans` ; aucun drapeau `suspect` redondant sur la pile (seul `is_slip(nœud)` est testé à la lecture).
* **Minimalisme des arcs :**
  * **`$v`** : vrai avalent à **0 arc** (suppression de `subj → *$ctx`).
  * **`$z` (Option Z2)** : **0 arc** en mode `Auto{}` ou `Suspect{}` (sans erreur) ; **1 arc `about → r_k`** figé à `@t_k` uniquement lorsque `topic == NodeId(r_k)`.
* **Hors périmètre :** `$opnmy` (Réplique 3) reste dans son état provisoire en attendant son chantier dédié.

---

## 1. Le dialogue rejoué (version principale : « bâton de thème » sans locus produit)

### Réplique 1 — `C1` (Client) : *18 mots (13 utiles, 5 raté)* — *[anciennement 21]*

> « Bonjour ! Je voudrais… un gâteau — oups ! Une baguette bien cuite, et une autre, blanche. »

```text
$z bonjour
$vso vouloir $ata gâteau $fix
$vso vouloir $ata baguette cuite bien $set $oth baguette blanche $e
```

* **`$z bonjour`** (`topic = Auto{}`) : boîte `z`, **0 arc** (Z2).
* **`$vso vouloir $ata gâteau $fix`** : avortement précoce sans `$e` ; `$ata` lit `p1` sans modifier `topic` ; `gâteau` (`ga1`) est créé puis marqué `slip` (`is_slip(ga1) == true` suffit à la lecture).
* **`... baguette cuite bien $set $oth baguette blanche $e`** : `$set` promeut `b1` en `agg1` et ses **membres lexicaux** alimentent la pile `baguette = [b1, b2]`. Gain : **-3 mots** par rapport à deux phrases séparées.

### Réplique 2 — `C2` (Boulangère) : *28 mots* — *[anciennement 31]*

> « Bonjour ! La bien cuite, je n’en ai pas ; j’ai la blanche. J’ai des croissants chauds : combien en voulez-vous ? »

```text
$z bonjour
$vso avoir non $ata $prv baguette $e
$vso avoir $ata baguette $set croissant chaud $e
$pre question $vso vouloir $a $you $a croissant nombre $wh $e
```

* **`$z bonjour`** (`Auto{}`) : **0 arc**.
* **`$vso avoir non $ata $prv baguette $e`** : zéro mutation de `($me, $you)` — `$ata` lit `C2.me = p2` et `$prv baguette` lit `b1` sans réordonner `[b1, b2]`.
* **`$vso avoir $ata baguette $set croissant chaud $e`** : la perméabilité de `$set` permet de fusionner les deux phrases affirmatives (**8 mots** au lieu de 11) : `baguette` lit `b2` et `croissant chaud` auto-pushe `c1`.
* **`$pre question ... croissant nombre $wh $e`** : ouvre `?1` sur le nombre de `c1`. *(En s'appuyant sur l'intonation $E_{\text{corp}}$, omettre `$pre question` ramènerait la ligne de 11 à **9 mots**.)*

### Réplique 3 — `C1` (Client) : *39 mots (36 utiles, 3 raté)* — *[inchangé]*

> « Deux — non, trois ! Ma fille m’a dit : "Achète-moi un autre croissant chaud !" Je prends la baguette [blanche]. »

```text
$ans deux $fix
$ans trois $e
$opnmy mot fille $l1 $a $me
$pre ordre $vsoi acheter $a $you $a $oth croissant chaud $ate
$cls mot
$vsoi dire $a $l1 $a $lst $ctx mot $ate
$vso prendre $ata baguette $e
```

* **`$ans deux $fix`** auto-pushe `deux` (`d1`, désormais dans la pile) puis le marque `slip` sans fermer `?1` ; **`$ans trois $e`** auto-pushe `trois` et trace `bind → ?1`.
* Dans **`$opnmy mot`** *(chantier ouvert)*, `$l1` épingle `fille`, `topic` bascule localement en `Auto{}` (donc `$ate` = `me_k` = `fille`) et `$oth croissant chaud` pousse `c2` sur la pile globale (`croissant = [c1, c2]`).
* Après `$cls mot`, `topic` revient à `Auto{}` (`$ate` = `p1`) et `baguette` nu vise toujours `b2`.

### Réplique 4 — `C2` (Boulangère) : *30 mots (24 utiles, 6 raté)* — *[anciennement 32]*

> « La baguette et les croissants [du comptoir], ça coûte six euros… oups, cinq euros ! Vous payez comment ? »

```text
$abo baguette $set $prv croissant
$vso coûter $ata euro 6 $fix
$vso coûter $ata $oth euro 5 $e
$pre question $sv $you $a payer $e $post moyen $a $wh $e
```

* **`$abo baguette $set $prv croissant`** (**5 mots, zéro `$l1`**) : `baguette` lit `b2`, `$prv croissant` contourne `c2` pour lire `c1`, et **`topic` se verrouille sur `NodeId(agg2)`** (`baguette $set croissant`). *(Dans la version précédente, `$l1` était nécessaire parce qu'on anticipait le retour à `$me` en R5.)*
* **`$vso coûter $ata euro 6 $fix`** (**6 mots**, sans `$e`) : `topic` n'est que *lu* et reste `NodeId(agg2)` ; `euro` (`e1`) est créé puis marqué `slip`.
* **`$vso coûter $ata $oth euro 5 $e`** : `$oth` obligatoire pour contourner `e1(slip)` et pousser `e2`.
* La question ouvre `?2` sur le moyen de paiement (sans `$pre question`, **10 mots** au lieu de 12 via prosodie).

### Réplique 5 — `C1` (Client) : *16 mots* — *[anciennement 15, mais zéro `$l2`]*

> « Par carte ! Je vous la donne. Merci beaucoup ! »

```text
$ans carte $e
$svoi $me $a donner $a carte $a $you $e
$z merci $post beaucoup
```

* **`$ans carte $e`** (**3 mots, zéro `$l2`**) : lie `?2` et auto-pushe `carte` (`ca1`) grâce à l'extension de `($oth, $prv)` à `$ans`.
* **`$svoi $me $a donner $a carte $a $you $e`** : `C1` relit `carte` nu et laisse volontairement `topic` sur `NodeId(agg2)` — il **passe le bâton** plutôt que de casser le thème.
* **`$z merci $post beaucoup`** (Z2) : comme `topic == NodeId(agg2)`, émet **1 arc `about → agg2`** (*« merci pour ce lot ! »*, ici sémantiquement pertinent).

### Réplique 6 — `C2` (Boulangère) : *13 mots* — *[inchangé en longueur, zéro `$l1`]*

> « Je vous donne le tout. Merci et au revoir ! »

```text
$vsoi donner $a $me $ata $you $e
$abo $you
$z merci
$z au-revoir
```

* **`$vsoi donner $a $me $ata $you $e`** (**7 mots**) : grâce à la macro `$ata` (`$a` + `$t` + `$a`), le lot `agg2` resté dans `topic` passe directement en objet (`V = donner`, `S = $me`, `O = $t = agg2`, `I = $you`) — **même longueur** que `$vsoi donner $ata $l1 $a $you $e`, sans aucun locus !
* **`$abo $you`** verrouille `topic = NodeId(p1)` pour orienter `about → p1` sur `$z merci` et `$z au-revoir`.

### Bilan volumétrique

* **Total :** **144 mots** (**130 utiles**, 14 dans les 3 ratés), contre **151 mots** exactement sur la version précédente (`21 + 31 + 39 + 32 + 15 + 13`, soit **-7 mots**).
* **Répartition :** **53 lexèmes** et **91 particules/déictiques/loci (~63 %)**.
* **Loci utilisés :** hors `$opnmy` (R3), **aucun locus `$l1`–`$l3` n'est utilisé** dans tout le dialogue.

---

## 2. Variantes idiomatiques révélées par le nouveau modèle

| Variante | Réplique concernée | Effet VM & coût |
| :--- | :--- | :--- |
| **Option A en R5 (reprise de main par `$abo $me`)** | `$ans carte $e`<br>`$abo $me`<br>`$vsoi donner $ata carte $a $you $e`<br>`$z merci $post beaucoup` | **Exactement 16 mots aussi en R5** : `$abo $me` nu réactive `Auto{}` (`$ata` = `p1`, `$z merci` → **0 arc**). En revanche, `topic` ayant lâché le lot, R4 doit reprendre `$l1` (**+1 mot** global : 145 mots). |
| **Clôture neutre en R6 (`$abo $me` au lieu de `$abo $you`)** | `$vsoi donner $a $me $ata $you $e`<br>`$abo $me`<br>`$z merci`<br>`$z au-revoir` | **13 mots aussi** : remet `topic ← Auto{}` (**0 arc** sur les deux formules via Z2) et laisse la boutique « propre » pour le client suivant sans verrou résiduel sur `p1`. |

*Note sur `Suspect{}` + Z2 :* si la boulangère avait raté son `$abo` en R4 (`$abo baguette $set croissant $fix $z pardon $abo baguette $set $prv croissant`), l'Option Z2 laisse passer `$z pardon` avec **0 arc** sur `Suspect{}` tout en gardant le garde-fou actif sur `$t` jusqu'au second `$abo`.

---

## 3. Nouveaux idiomatismes émergents

| Idiome Nuudiri | Patron | Gain / effet |
| :--- | :--- | :--- |
| **La liste en un souffle (`$set` + pile LIFO)** | `$vso <V> $ata <A> $set <B> $e` | **-3 mots** en R1 (`11` vs `14`) et **-3 mots** en R2 (`8` vs `11`) tout en alimentant `($oth, $prv)` sur chaque membre. |
| **L'écho `$ans` nu** | `$ans <X> $e` … `<X>` | Évite un locus dès qu'on reprend un mot court (`carte`, `M1`/`M2`) juste après une réponse. |
| **Le bâton de thème objet** | `$vsoi <V> $a $me $ata $you $e` | Permet à deux interlocuteurs de s'échanger le lot thématisé en **7 mots** sans poser `$l1` ni payer `$abo $me` (et fait pointer `$z merci` vers le lot en R5). |
| **L'échange « bâton » vs « reset »** | R5 : `$svoi $me …` (bâton) vs `$abo $me` + `$vsoi … $ata` (reset) | Coût strictement égal à l'intérieur de la réplique (**16 mots**) : le locuteur choisit selon qu'il veut garder le sujet commun ou reprendre `Auto{}`. |
| **La sortie hygiénique `$abo $me`** | `$abo $me $z merci $z au-revoir` | Réinitialise l'ancrage automatique en fin de transaction (au lieu d'un `$abo $you` qui laisse `topic` verrouillé sur le client qui part). |
| **L'avortement sec sans `$e`** | `… $fix` | Gain de **1 mot** sur chaque reprise (`$vso coûter $ata euro 6 $fix`, 6 mots). |
| **La question nue à prosodie** | `$vso vouloir $a $you $a croissant nombre $wh $e` | **-2 mots par question** (`-4` sur le dialogue → **140 mots**) en laissant $E_{\text{corp}}$ porter la modalité interrogative. |

---

## 4. Micro-frictions restantes et pistes de suite

* **Oublier la clôture de thème avant `$z au-revoir` :** si `C2` omettait `$abo $you` ou `$abo $me` en R6 (11 mots), `$z au-revoir` hériterait de `topic = agg2` et tracerait cocassement `about →` baguette et croissants.
* **Mesures après `$fix` :** `$oth euro 5` reste imposé par l'aveuglement lexical de la VM sur `e1(slip)`.
* **Dernier locus et chantier ouvert :** `$opnmy` (R3) concentre le seul locus résiduel (`$l1`) et la question de l'empilement de son en-tête (`fille`). Si `fille` entre dans la pile lors du chantier `$opnmy`, tout ce dialogue de 6 répliques passe à **zéro locus**.
* **Prochains chantiers possibles :**
  * ouvrir le chantier **`$opnmy`** (en-tête dans `($oth, $prv)`, sauvegarde/restauration de `TopicState` et `ctx`, comportement de `$fix $ctx`) ;
  * tester un dialogue à **3 locuteurs** pour éprouver `$you` et le mode multi-locuteurs.