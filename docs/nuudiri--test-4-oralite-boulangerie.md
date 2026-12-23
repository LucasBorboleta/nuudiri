# Nuudiri : test de dialogue chez la boulangère (v3 — `$opnmy` en position de queue)

> *Statut : Mémo autonome de test / v3 intégrant `$opnmy` anonyme en position de queue (héritage `S → me, I → you`) et `$cls` nu. Prend la suite de `nuudiri--test-dialogue-boulangerie-v2.md`.*

> **Licence :** Nuudiri, une langue construite. Copyright (C) 2015-2026 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) — Licence Creative Commons BY-NC-SA. ![](../pictures/CC-BY-NC-SA.png)

---

## 1. Hypothèses actives pour cette version

* **Modèle à coroutines & ancrage automatique :** `C1` (`p1`, client) et `C2` (`p2`, boulangère) partagent le Tableau Noir (`ctx = han`) et démarrent chacun avec `topic = Auto{}`. Un `$abo $me` nu réactive `Auto{}` ; un `$abo` qualifié verrouille `topic` sur une cible explicite (ici `$abo $you` en R6 verrouille `topic` sur `p1`).
* **Option Z2 sur `$z` :** `0` arc en mode `Auto{}` (ou `Suspect{}`), et `1` arc `about → r_k` lorsqu'un `$abo` explicite est actif.
* **Pile LIFO globale & `($fix, slip)` :** `($oth, $prv)` fonctionnent sur les lexèmes des slots actanciels ainsi que dans `$set`, `$seq`, `$agg` (hors `<type>`) et `$ans`. `$prv` effectue une lecture en position 2 **sans réordonner la pile**.
* **Discours rapporté en queue (`A - B`) :** `$opnmy` sans clé placé dans le dernier slot d'une proposition `A` ouvre un cadre anonyme `ctx_k`. Comme la particule suivante (`$pre`) est une ouvrante d'énoncé (hors `$fix`), la VM hérite automatiquement `me ← A.subj` et `you ← A.iobj`, passe `topic` à `Auto{}`, puis `$cls` nu referme `ctx_k`, restaure le cadre parent et referme `A`.
* **Point formel encore en attente :** la qualification possessive `fille $me` reste supposée valide ici en attendant son intégration formelle dans le mémo de syntaxe global.

---

## 2. Script complet (`R1`–`R6`)

### R1 — `C1` (client)
> « Bonjour ! Je voudrais un gâteau — non, une baguette bien cuite et une autre baguette blanche ! »

```text
$z bonjour
$vso vouloir $ata gâteau $fix
$vso vouloir $ata baguette cuite bien $set $oth baguette blanche $e
```
* **Décompte :** `2 + 5 + 11` = **18 mots** (13 utiles, 5 ratés ; 9 `P` / 9 `L`).
* **Trace :** `$z bonjour` émet 0 arc (`Auto{}`). `gâteau_1` est marqué `slip` (`$fix`). `baguette_1` (`cuite bien`) puis `baguette_2` (`blanche`, via `$oth`) sont empilées : sommet LIFO `baguette` = `[baguette_2, baguette_1]`.

---

### R2 — `C2` (boulangère)
> « Bonjour ! Je n'ai pas la [baguette cuite bien]. J'ai la baguette [blanche] et le croissant chaud. Combien de croissants voulez-vous ? »

```text
$z bonjour
$vso avoir non $ata $prv baguette $e
$vso avoir $ata baguette $set croissant chaud $e
$pre question $vso vouloir $a $you $a croissant nombre $wh $e
```
* **Décompte :** `2 + 7 + 8 + 11` = **28 mots** (28 utiles, 0 raté ; 16 `P` / 12 `L`).
* **Trace :** `$z bonjour` émet 0 arc (`Auto{}`). `$prv baguette` lit `baguette_1` (`cuite bien`, position 2 sans réordonner la pile), puis `baguette` nu en ligne 3 relit le sommet `baguette_2` (`blanche`). `croissant_1` (`chaud`) est empilé.

---

### R3 — `C1` (client)
> « Deux — non, trois ! Ma fille m'a dit : "Achète-moi un autre croissant chaud !" Je prends la baguette [blanche]. »

```text
$ans deux $fix
$ans trois $e
$isvo $me $a fille $me $a dire $a $opnmy
$pre ordre $vsoi acheter $a $you $a $oth croissant chaud $ate
$cls
$vso prendre $ata baguette $e
```
* **Décompte :** `3 + 3 + 9 + 11 + 1 + 5` = **32 mots** (29 utiles, 3 ratés ; 22 `P` / 10 `L`).
* **Trace :**
  * `$isvo` place `$opnmy` dans le **dernier slot** (`O`) — topologie linéaire `A - B` (aucun constituant sémantique de `A` ne reste en attente après `$opnmy`).
  * Le jeton suivant (`$pre`) étant une ouvrante d'énoncé : sauvegarde `SavedFrame(p1, p2, han, Auto{}, true)`, bascule `me ← fille_1`, `you ← p1`, `topic ← Auto{}`, `A.obj ← ctx_1`.
  * Dans `ctx_1` : `$vsoi acheter` a `S = $you` (`p1`), `O = croissant_2` (`$oth croissant chaud`, empilé sur `[croissant_2, croissant_1]`), `I = $ate` (`Auto{}` = `fille_1`).
  * `$cls` nu ferme `ctx_1`, restaure `(p1, p2, han, Auto{})` et referme `$isvo` sans `$e` supplémentaire.
  * `$vso prendre $ata baguette $e` lit `p1` (`Auto{}`) et `baguette_2` (`blanche`).
* **Gain par rapport à la v2 :** le bloc citation passe de **30 à 21 mots (-9 mots, -30 %)** ; R3 passe de **41 à 32 mots (-9 mots, -22 %)**, sans répétition de clé ni de `fille`/`$me`.

---

### R4 — `C2` (boulangère)
> « La baguette [blanche] et le [premier] croissant coûtent 6 euros — non, 5 euros ! Comment payez-vous ? »

```text
$abo baguette $set $prv croissant
$vso coûter $ata euro 6 $fix
$vso coûter $ata $oth euro 5 $e
$pre question $sv $you $a payer $e $post moyen $a $wh $e
```
* **Décompte :** `5 + 6 + 7 + 12` = **30 mots** (24 utiles, 6 ratés ; 19 `P` / 11 `L`).
* **Trace :** `$prv croissant` saute `croissant_2` (empilé globalement pendant `ctx_1`) et relit `croissant_1`. `topic` de `C2` est verrouillé sur l'ensemble `{baguette_2, croissant_1}`. `euro 6` est marqué `slip` par `$fix` ; `$oth euro 5` contourne l'instance annulée.

---

### R5 — `C1` (client)
> « Par carte. Je vous donne la carte. Merci beaucoup ! »

```text
$ans carte $e
$svoi $me $a donner $a carte $a $you $e
$z merci $post beaucoup
```
* **Décompte :** `3 + 9 + 4` = **16 mots** (16 utiles, 0 raté ; 11 `P` / 5 `L`).
* **Trace :** `C1` conserve `topic = Auto{}` ; `$z merci $post beaucoup` émet 0 arc sous l'Option Z2.

---

### R6 — `C2` (boulangère)
> « Je vous les donne [la baguette et le premier croissant]. Merci ! Au revoir ! »

```text
$vsoi donner$a $me$ata $you$e
$abo$you
$z merci$z au-revoir
```
* **Décompte :** `7 + 2 + 2 + 2` = **13 mots** (13 utiles, 0 raté ; 10 `P` / 3 `L`).
* **Trace :** « bâton de thème » en `$vsoi` : `$ata` consomme le thème verrouillé de `C2` (`{baguette_2, croissant_1}`). `$abo $you` déverrouille le lot en réancrant `topic` sur `p1` : sous l'Option Z2, `$z merci` et `$z au-revoir` émettent `about → p1` (un `$abo $me` aurait réactivé `Auto{}` avec 0 arc).

---

## 3. Bilan chiffré et comparaison v2 → v3

| Réplique | Locuteur | Mots v2 (`$new $ctx` + `$opnmy` nommé) | Mots v3 (`$opnmy` en queue) | Utiles / ratés (v3) | `P` / `L` (v3) | Loci `$l1`–`$l3` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **R1** | `C1` | 18 | **18** | 13 / 5 | 9 / 9 | 0 |
| **R2** | `C2` | 28 | **28** | 28 / 0 | 16 / 12 | 0 |
| **R3** | `C1` | 41 | **32** (-9) | 29 / 3 | 22 / 10 | 0 |
| **R4** | `C2` | 30 | **30** | 24 / 6 | 19 / 11 | 0 |
| **R5** | `C1` | 16 | **16** | 16 / 0 | 11 / 5 | 0 |
| **R6** | `C2` | 13 | **13** | 13 / 0 | 10 / 3 | 0 |
| **Total** | — | **146** (132 / 14 ; 92 `P` / 54 `L`) | **137** (-9) | **123 / 14** | **87 / 50** | **0** |

* **Part grammaticale (`P` et déictiques) :** 87 / 137 ≈ **63,5 %** en v3 (contre 92 / 146 ≈ 63,0 % en v2). La baisse brute (-9 mots) retire 5 jetons de `P` (`$new`, `$ctx`, `$opnmy`, `$a`, `$me`) et 4 lexèmes (`mot` ×3, `fille` ×1).
* **Évolution globale :** ~151 mots (v1) → **146 mots** (v2, `$new $ctx` + `$opnmy` nommé, 0 locus) → **137 mots** (v3, `$opnmy` en queue, 0 locus).