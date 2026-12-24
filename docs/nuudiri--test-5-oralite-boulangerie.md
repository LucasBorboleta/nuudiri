# Nuudiri : test de dialogue chez la boulangère (v4 — `$prm` / `$pom` et `$opnmy` en queue)

> *Statut : Mémo autonome de test / v4 appliquant la scission `$prm` / `$pom` (modifieurs nominaux alignés sur `$x ... $e` sans `$q`) et `$prc` / `$poc` (connecteurs parallèles `L+` sans `$a` ni second `$e`), en conservant `$opnmy` en position de queue. Prend la suite de `nuudiri--test-4-oralite-boulangerie.md`.*

> **Licence :** Nuudiri, une langue construite. Copyright (C) 2015-2026 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) — Licence Creative Commons BY-NC-SA. ![](../pictures/CC-BY-NC-SA.png)

---

## 1. Hypothèses actives pour cette version

* **Coroutines & ancrage automatique :** `C1` (`p1`, client) et `C2` (`p2`, boulangère) partagent le Tableau Noir (`ctx = han`) et démarrent chacun avec `topic = Auto{}`. `$abo $me` nu réactive `Auto{}` ; un `$abo` qualifié verrouille `topic` (ex. `$abo $you` en R6 verrouille `p1`).
* **Option Z2 sur `$z` :** `0` arc en mode `Auto{}` (ou `Suspect{}`), et `1` arc `about → r_k` lorsqu’un `$abo` explicite est actif.
* **Pile LIFO globale & `($fix, slip)` :** `($oth, $prv)` couvrent les slots actanciels, `$set`, `$seq`, `$agg` (hors `<type>`) et `$ans`. `$prv` lit la position 2 **sans réordonner la pile**.
* **Discours rapporté en queue (`A - B`) :** `$opnmy` sans clé en dernier slot hérite `me ← A.subj`, `you ← A.iobj`, `topic ← Auto{}` ; `$cls` nu referme `ctx_k`, restaure `SavedFrame` (dont `central_anchor = dire`) et referme `A`.
* **Modifieurs `$prm` / `$pom` & connecteurs `$prc` / `$poc` :** `$pre` / `$post` sont remplacés par **`$prm` / `$pom`** (chaîne nominale sans `$q` ni `$lst $ctx`, sans `$a` ni `$e`). En R4, `$post moyen $a $wh $e` devient **`$pom moyen $wh`** (**-2 mots**).
* **Point formel encore en attente :** la qualification déictique `fille $me` reste supposée valide ici en attendant sa formalisation dans `$x ... $e`.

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
* **Trace :** `$z bonjour` émet 0 arc (`Auto{}`). `gâteau_1` passe en `slip` (`$fix`). `baguette_1` (`cuite bien`) puis `baguette_2` (`blanche`, via `$oth`) sont empilées : pile `baguette` = `[baguette_2, baguette_1]`.

---

### R2 — `C2` (boulangère)
> « Bonjour ! Je n’ai pas la [baguette cuite bien]. J’ai la baguette [blanche] et le croissant chaud. Combien de croissants voulez-vous ? »

```text
$z bonjour
$vso avoir non $ata $prv baguette $e
$vso avoir $ata baguette $set croissant chaud $e
$prm question $vso vouloir $a $you $a croissant nombre $wh $e
```
* **Décompte :** `2 + 7 + 8 + 11` = **28 mots** (28 utiles, 0 raté ; 16 `P` / 12 `L`).
* **Trace :** `$prv baguette` lit `baguette_1` (`cuite bien`, sans réordonner) ; `baguette` nu en ligne 3 relit `baguette_2` (`blanche`). `croissant_1` (`chaud`) est empilé. `$prm question` remplace `$pre question` (même coût, arrêt immédiat sur `$vso`).

---

### R3 — `C1` (client)
> « Deux — non, trois ! Ma fille m’a dit : "Achète-moi un autre croissant chaud !" Je prends la baguette [blanche]. »

```text
$ans deux $fix
$ans trois $e
$isvo $me $a fille $me $a dire $a $opnmy
$prm ordre $vsoi acheter $a $you $a $oth croissant chaud $ate
$cls
$vso prendre $ata baguette $e
```
* **Décompte :** `3 + 3 + 9 + 11 + 1 + 5` = **32 mots** (29 utiles, 3 ratés ; 22 `P` / 10 `L`).
* **Trace :** `$opnmy` en queue ouvre `ctx_1` (`me = fille_1`, `you = p1`, `topic = Auto{}`, `pending_pre` réinitialisée). `$prm ordre` porte uniquement sur `acheter` dans `ctx_1`. `croissant_2` (`chaud`, via `$oth`) est empilé globalement (`[croissant_2, croissant_1]`). `$cls` referme `ctx_1` et `$isvo`, puis `$vso prendre $ata baguette $e` lit `p1` et `baguette_2`.

---

### R4 — `C2` (boulangère)
> « La baguette [blanche] et le [premier] croissant coûtent 6 euros — non, 5 euros ! Comment payez-vous ? »

```text
$abo baguette $set $prv croissant
$vso coûter $ata euro 6 $fix
$vso coûter $ata $oth euro 5 $e
$prm question $sv $you $a payer $e $pom moyen $wh
```
* **Décompte :** `5 + 6 + 7 + 10` = **28 mots** (22 utiles, 6 ratés ; 17 `P` / 11 `L`).
* **Trace :** `$prv croissant` saute `croissant_2` et lit `croissant_1`. `topic` de `C2` se verrouille sur `{baguette_2, croissant_1}`. `euro 6` est marqué `slip` ; `$oth euro 5` le contourne. En ligne 4, **`$pom moyen $wh`** exploite l’ouverture de `$pom` au registre nominal (sans `$q` ni `$lst $ctx`) : `$wh` est admis directement en queue, **sans `$a` ni `$e`**, économisant **2 mots de `P`** par rapport à `$post moyen $a $wh $e` (v3).

---

### R5 — `C1` (client)
> « Par carte. Je vous donne la carte. Merci beaucoup ! »

```text
$ans carte $e
$svoi $me $a donner $a carte $a $you $e
$z merci $pom beaucoup
```
* **Décompte :** `3 + 9 + 4` = **16 mots** (16 utiles, 0 raté ; 11 `P` / 5 `L`).
* **Trace :** `C1` reste en `Auto{}`. `$pom beaucoup` qualifie la boîte `g_z` (`merci`), qui émet 0 arc `about` sous l’Option Z2.

---

### R6 — `C2` (boulangère)
> « Je vous les donne [la baguette et le premier croissant]. Merci ! Au revoir ! »

```text
$vsoi donner $a $me $ata $you $e
$abo $you
$z merci
$z au-revoir
```
* **Décompte :** `7 + 2 + 2 + 2` = **13 mots** (13 utiles, 0 raté ; 10 `P` / 3 `L`).
* **Trace :** `$ata` lit le lot verrouillé `{baguette_2, croissant_1}` de `C2`. `$abo $you` réancre `topic` sur `p1` (émet `about → p1` sur `$z merci` et `$z au-revoir`).

---

## 3. Bilan chiffré et évolution v2 → v3 → v4

| Réplique | Locuteur | v2 (`$new $ctx`) | v3 (`$opnmy` queue) | **v4 (`$prm`/`$pom`)** | Utiles / ratés (v4) | `P` / `L` (v4) | Loci `$l1`–`$l3` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **R1** | `C1` | 18 | 18 | **18** | 13 / 5 | 9 / 9 | 0 |
| **R2** | `C2` | 28 | 28 | **28** | 28 / 0 | 16 / 12 | 0 |
| **R3** | `C1` | 41 | 32 | **32** | 29 / 3 | 22 / 10 | 0 |
| **R4** | `C2` | 30 | 30 | **28** (-2) | 22 / 6 | 17 / 11 | 0 |
| **R5** | `C1` | 16 | 16 | **16** | 16 / 0 | 11 / 5 | 0 |
| **R6** | `C2` | 13 | 13 | **13** | 13 / 0 | 10 / 3 | 0 |
| **Total** | — | **146** (92 `P` / 54 `L`) | **137** (87 `P` / 50 `L`) | **135** (-2) | **121 / 14** | **85 / 50** | **0** |

* **Part grammaticale (`P` et déictiques) :** `85 / 135` ≈ **63,0 %** (contre `87 / 137` ≈ 63,5 % en v3 et `92 / 146` ≈ 63,0 % en v2).
* **Trajectoire globale :** ~151 mots (v1) → **146 mots** (v2) → **137 mots** (v3) → **135 mots** (v4, **0 locus**).

---

## 4. Annexe — illustrations hors décompte (usage de `$poc` et alternative verbale)

* **Variante verbale pour R4 ligne 4** (si l’on préfère `$wh` dans un slot verbal plutôt que dans `$pom`) :
  ```text
  $prm question $vso utiliser $a $you $a paiement moyen $wh $e   # 11 mots (+1 mot vs $pom moyen $wh)
  ```
* **Illustration d’un `$poc` en R5** (*« Merci parce que vous m’avez aidé ! »*, `$z` en position `A`, `$ate` = `$a p1 $e`) :
  ```text
  $z merci $poc cause $vso aider$a $you $ate                   # 9 mots (au lieu de 4 mots pour $z merci$pom beaucoup)
  ```