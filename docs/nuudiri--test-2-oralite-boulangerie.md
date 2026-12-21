# Nuudiri : test de dialogue — la boulangerie (`$oth`, `$prv`, `$fix`)

> *Statut : Mémo de test — Épreuve orale et pragmatique*

## Convention de tour de parole retenue pour le test

À chaque changement d'interlocuteur :
* **`($me, $you)`** basculent sur le nouveau locuteur / allocutaire ;
* **`$t`** repart sur **`$me`** ;
* **`abo_actif`** repart sur **`$ctx`** ;
* le **Tableau Noir**, les **piles LIFO `($oth, $prv)`** et les **loci `$l1`–`$l3`** restent partagés d'un bout à l'autre du dialogue.

---

## 1. Le dialogue (6 répliques)

### Réplique 1 — Client (C) : *21 mots (16 utiles)*
> « Bonjour ! Je voudrais… un gâteau — oups ! Une baguette bien cuite, et une autre, blanche. »

```text
$z bonjour
$vso vouloir $ata gâteau $fix
$vso vouloir $ata baguette cuite bien $e
$vso vouloir $ata $oth baguette blanche $e
```

* **`$z bonjour`** (2 mots) : `about → $ctx` (la boulangère est identifiée par $E_{\text{corp}}$) ; **`$t` reste sur `$me` (C)**.
* **`$vso vouloir $ata gâteau $fix`** (5 mots) : `gâteau` est auto-pushé (`ga1`) puis passe `suspect` ; la boîte est marquée `slip` avant même la clôture `$e` (`$t`, seulement lu, reste valide).
* **`baguette`** : `b1` (`cuite` ← `bien`) puis `$oth` pousse `b2` (`blanche`) → pile **`baguette = [b1, b2]`**.

---

### Réplique 2 — Boulangère (B) : *31 mots*
> « Bonjour ! La bien cuite, je n’en ai pas ; j’ai la blanche. J’ai des croissants chauds : combien en voulez-vous ? »

```text
$z bonjour
$vso avoir non $ata $prv baguette $e
$vso avoir $ata baguette $e
$vso avoir $ata croissant chaud $e
$pre question $vso vouloir $a $you $a croissant nombre $wh $e
```

* **`$prv baguette`** (7 mots pour la phrase) rappelle **`b1`** sans réordonner la pile (`[b1, b2]` inchangée), et **`baguette` nu** (5 mots) rappelle immédiatement **`b2`** — zéro adjectif répété, zéro locus mobilisé.
* **`croissant chaud`** auto-push **`c1`** ; dans la question, **`croissant` nu** reprend `c1` et `nombre $wh` y ouvre **`?1`**.

---

### Réplique 3 — Client (C) : *39 mots (36 utiles)*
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

* **`$ans deux $fix`** (3 mots) marque le premier `$ans` `slip` sans clore `?1` ; **`$ans trois $e`** lie `?1` à `trois`.
* Dans **`$opnmy mot`**, `$t` bascule sur `me_k` (la fille) : **`$ate`** se lit donc automatiquement *« pour moi »* en fin de `$vsoi`.
* **`$oth croissant chaud`** pousse **`c2`** sur la pile **globale** perméable (`croissant = [c1, c2]`).
* Après `$cls mot`, `$t` revient sur C : **`$vsoi dire $a $l1 $a $lst $ctx mot $ate`** (9 mots) attribue la citation, puis **`baguette` nu** vise toujours `b2`.

---

### Réplique 4 — Boulangère (B) : *33 mots (26 utiles)*
> « La baguette et les croissants [du comptoir], ça coûte six euros… oups, cinq euros ! Vous payez comment ? »

```text
$abo baguette $set $prv croissant $l1
$vso coûter $ata euro 6 $e $fix
$vso coûter $ata $oth euro 5 $e
$pre question $sv $you $a payer $e $post moyen $a $wh $e
```

* **`$abo baguette $set $prv croissant $l1`** (6 mots) contourne **`c2`** (la citation de la fille) grâce à **`$prv croissant`** (`c1`), regroupe `b2` et `c1`, et fixe `$t = abo_actif = $l1 = agg1`. *(Voir friction n° 1 sur `$prv` dans `$set`.)*
* **`$vso coûter $ata euro 6 $e $fix`** (7 mots) : `$t` et `$l1` ne sont que *lus* (ils restent valides), mais **`euro`**, auto-pushé (`e1`), passe **`suspect`**.
* **`$vso coûter $ata $oth euro 5 $e`** (8 mots) : **`$oth`** est **obligatoire** pour contourner `e1(suspect)` et pousser `e2` (`[e1(suspect), e2]`).
* La question finale ouvre **`?2`** sur le moyen de paiement (12 mots) — plus courte que d'énumérer une alternative `$agg xor $a carte $a espèce $ee` (14 mots).

---

### Réplique 5 — Client (C) : *15 mots*
> « Par carte ! Je vous la donne. Merci beaucoup ! »

```text
$ans carte $l2 $e
$vsoi donner $ata $l2 $a $you $e
$z merci $post beaucoup
```

* **`$ans carte $l2 $e`** (4 mots) lie `?2` à `carte` et l'épingle dans **`$l2`** pour une coréférence stricte dans la phrase suivante.
* **`$vsoi donner $ata $l2 $a $you $e`** (7 mots) transfère `$l2` avec `$t = C` ; **`$z merci $post beaucoup`** ferme le tour sans `$e`.

---

### Réplique 6 — Boulangère (B) : *13 mots*
> « Je vous donne le tout. Merci et au revoir ! »

```text
$vsoi donner $ata $l1 $a $you $e
$abo $you
$z merci
$z au-revoir
```

* **`$l1`** restitue d'un coup `b2 $set c1` sans redécrire les produits.
* **`$abo $you`** (2 mots) oriente `about` des deux formules `$z` suivantes vers C — les omettre ferait passer la réplique de 13 à **11 mots** en s'appuyant sur le regard ($E_{\text{corp}}$).

**Bilan volumétrique :** **152 mots** au total (**137 mots utiles**, 15 mots absorbés par 3 ratés naturels), avec seulement **2 loci** utilisés sur 3 (`$l1`, `$l2`).

---

## 2. Tournures idiomatiques émergentes

| Idiome Nuudiri | Patron | Gain cognitif / articulaire |
| :--- | :--- | :--- |
| **Le salut nu** | `$z bonjour` *(sans `$abo $you`)* | Préserve **`$t = $me`** (évite de payer `$abo $me` juste après pour parler de soi). |
| **La voix « je » par défaut** | `$vso <V> $ata <O> $e` / `$vsoi <V> $ata <O> $a <I> $e` | **4 mots de squelette** au lieu de 6 (`$svo $me $a <V> $a <O> $e`), et bascule en *« pour moi »* dans `$opnmy` (`$vsoi acheter $a $you $a <O> $ate`). |
| **L'opérateur de manque « avoir-non »** | `$vso avoir non $ata <X> $e` | **1 mot de moins** que `$pre non $vso avoir $ata <X> $e` (7 mots vs 8 sur `$prv baguette`). |
| **L'avortement précoce** | `... $fix` *(sans `$e`)* | Permet de couper une phrase ou un `$ans` en vol (`$ans deux $fix`), sans payer la clôture `$e`. |
| **Le couple `($prv, mot nu)`** | `$prv baguette` … `baguette` | Distingue deux objets jumeaux **sans répéter les adjectifs ni réserver de loci**. |
| **La facture par `coûter` plutôt que `$post contre`** | `$abo <lot> $l1` + `$vso coûter $ata euro 5 $e` | **6 mots** pour le prix (au lieu de **13** avec `$vsoi vendre $ata $l1 $a $you $e $post contre $a euro 5 $e`, soit **~54 % plus court**). |
| **Le discours rapporté minimal** | `$opnmy mot ... $cls mot` + `$vsoi dire $a $l1 $a $lst $ctx mot $ate` | **9 mots** d'attribution (vs 11 en `$svoi`), sans aucune parenthèse ouvrante anticipée. |
| **La question ouverte à moyen** | `$pre question $sv $you $a payer $e $post moyen $a $wh $e` | **12 mots** (vs 14 pour `$agg xor $a carte $a espèce $ee`) et réponse ultra-courte en `$ans`. |

---

## 3. Frictions et pistes à trancher

1. **Membres lexicaux de `$set`/`$seq`/`$agg` et de `$ans` face à `($oth, $prv)` :**
   La section `2.2.1` exclut « les boîtes (`$agg`, `$set`, `$seq`, `$ctx`) » et limite `($oth, $prv)` aux slots de `$v`–`$isvo` et à `$abo`. En pratique :
   * **`$abo baguette $set $prv croissant $l1`** (R4) : on souhaite exclure la *boîte* `$set` du cache, mais laisser ses *membres lexicaux* accéder normalement à la pile (sinon il faudrait 26 mots via 3 `$abo` successifs).
   * **`$ans carte $l2 $e`** (R5) : sans accès d'`$ans` à la pile, on est obligé de dépenser un locus `$l2` juste pour reprendre `carte` dans la phrase suivante.
2. **Contamination du cache par une mention non spécifique sous `$opnmy` :**
   En R3, la fille évoque *« un autre croissant chaud »* (mention générique). Comme la pile est globalement perméable, **`$oth croissant chaud`** déplace `c1` en `$prv` — forçant la boulangère à dire **`$prv croissant`** en R4 pour parler de ses propres croissants.
3. **Unités de mesure après `$fix` (`$oth euro 5`) :**
   Corriger *« six euros »* en *« cinq euros »* oblige formellement à dire **`$oth euro 5`** en R4 parce que `euro` (`e1`) a été marqué `suspect` lors du `$fix`. Les unités de mesure (`euro`, `gramme`, `mètre`) ne fonctionnent pas cognitivement comme des objets individuels, mais les exclure du cache réclamerait de connaître la classe lexicale.
4. **En-tête d'`$opnmy` et `qual` collé sur un référent partagé :**
   * En R3, `fille` dans **`$opnmy mot fille $l1 $a $me`** ne peut pas être repris par `fille` nu après `$cls mot` si l'en-tête d'`$opnmy` reste hors portée de `2.2.1`, obligeant à immobiliser **`$l1`**.
   * En R2, poser `nombre $wh` directement sur **`croissant` (`c1`)** greffe ce qualificatif interrogatif sur le nœud des croissants chauds partagés.

---

## 4. Points ouverts pour la prochaine session

* **Portée de `($oth, $prv)` (`2.2.1`) :** étendre l'accès aux *membres* de `$set`/`$seq`/`$agg`, aux valeurs de `$ans` et à l'en-tête d'`$opnmy` ?
* **Convention de tour de parole (`2.3.1`) :** officialiser `$t ← $me` et `abo_actif ← $ctx` à chaque changement de locuteur ?
* **Précisions laissées en attente sur `_9` :**
  * comportement de `$t` et `abo_actif` lors d'un `$fix $ctx` sur un `$opnmy` ouvert (`suspect` vs restauration du parent) ;
  * clarification en `2.2.1` que l'exclusion des verbes vise le slot verbal des schémas prédicatifs.