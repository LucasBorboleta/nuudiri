# Nuudiri : modifieurs (`$prm` / `$pom`) et connecteurs parallèles (`$prc` / `$poc`)

> *Statut : Mémo autonome de spécification — scinde les anciens `$pre` / `$post` (unaires et binaires) en deux couples distincts à syntaxe dédiée : modifieurs nominaux plats (`$prm` / `$pom`) et connecteurs de clauses/contextes strictement parallèles (`$prc` / `$poc`, Approche 3 : `L+` lexical sans `$a` ni second `$e`). Complète `nuudiri--notes-vm-enchassements-connexions-et-opnmy-queue.md`.*

> **Licence :** Nuudiri, une langue construite. Copyright (C) 2015-2026 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) — Licence Creative Commons BY-NC-SA. ![](../pictures/CC-BY-NC-SA.png)

---

## 1. Motivations, nommage et charge cognitive

### 1.1. Pourquoi scinder `$pre` / `$post`

Les anciens `$pre` et `$post` cumulaient deux projections syntaxiques distinctes (à la manière de l’opposition *projection des opérateurs* / *projection des constituants* en *Role and Reference Grammar*) :
1. **Modification globale plate (adverbiale, modale, illocutoire ou circonstant nominal)** : `$pre question`, `$pre doute fort`, `$z merci $post beaucoup`, `$post moyen $a $wh $e`.
2. **Connexion entre une clause ou un contexte auxiliaire et une proposition centrale** : cause, condition, concession, temps, etc.

Les séparer sur la première lettre de la particule supprime la surcharge sur `$a`, évite les faux glissements en cas d’oubli d’un `$a` et clarifie la lecture orale.

### 1.2. Convention de nommage retenue

| Position | Modifieur plat (nominal) | Connecteur parallèle (clauses / `$z` / `$lst $ctx`) |
| :--- | :---: | :---: |
| **En tête (`pr`)** | **`$prm`** | **`$prc`** |
| **En queue (`po`)** | **`$pom`** | **`$poc`** |

* Symétrie à 3 lettres homogène avec le cœur de `P` (`$opn`/`$cls`, `$oth`/`$prv`, `$abo`/`$ans`, `$new`/`$lst`).
* Remplace les propositions `$preq`/`$postq` (faux-ami `q` / *question*) et `$prelnk`/`$postlnk` (trop longues). `$pom` et `$poc` restent immédiatement prononçables à l’oral.

### 1.3. Taille de phrase, parallélisme et rythmique cognitive

Pour une langue parlée, la longueur brute en mots n’est pas le seul critère : **la charge cognitive en mémoire de travail** compte tout autant. Deux choix découlent directement de ce principe :
* **Refus du double `$e` (`$e` vs `$e $e`) et de l’imbrication de connecteurs** : les connecteurs `$prc` / `$poc` forment une topologie plate en étoile autour d’un unique `central_anchor` (`A`), sans niveau de parenthèses à compter.
* **Répétition rythmique plutôt que boîte de contexte** : répéter une amorce identique (`$prc condition xor $v pleuvoir $e $prc condition xor $v neiger $e`) crée une cadence parallèle qui facilite le repérage syntaxique (amorçage structurel) et évite d’ouvrir puis de nommer une boîte abstraite (`$opn meteo … $cls meteo`) — tout en restant ici plus court (**15 mots** contre **22 mots**).

---

## 2. Règles formelles du quatuor

### 2.1. Modifieurs plats : `$prm` et `$pom`

Alignés sur l’inventaire d’une chaîne de qualification nominale **`$x ... $e`, privée de `$q`** (pas de ramification interne) et **sans `$lst $ctx`** (classé dans les constructions macros/contextes).

| Propriété | Règle |
| :--- | :--- |
| **Syntaxe** | `$prm <chaîne_nom>` (tête, cible `A` à venir) · `$pom <chaîne_nom>` (queue, cible `last_target`) |
| **Jetons admis** | Lexèmes de `L` (noms, qualificatifs, nombres, noms propres…) · ancres `$me`, `$you`, `$t` · loci `$l1`–`$l3` · `$wh` · `$oth`, `$prv` (+ `L`) · `$lst $l1`–`$l3` *(uniquement si admis dans `$x ... $e`, jamais `$lst $ctx`)* |
| **Jetons exclus** | `$q`, `$set`, `$seq`, `$agg`, `$lst $ctx`, et toute particule ouvrante ou de contrôle |
| **Condition d’arrêt (LL(1))** | Aucun `$e` propre : s’arrête dès la première particule hors inventaire nominal (`$v`–`$isvo`, `$z`, `$abo`, `$ans`, `$prm`, `$pom`, `$prc`, `$poc`, `$opn`, `$opnmy`, `$cls`, `$ins`, `$acc`, `$set`, `$seq`, `$agg`, `$new`, `$e`, `$fix`, `$lst $ctx` ou fin de tour) |
| **Sémantique / ordre** | Chaîne linéaire de dépendance (comme `$x ... $e`) ; interaction LIFO normale avec `($oth, $prv)` ; conservée avec son ordre d’émission `@t_k` |
| **Ramification** | Répéter `$prm` ou `$pom` pour attacher plusieurs modifieurs distincts |

### 2.2. Connecteurs parallèles : `$prc` et `$poc` (Approche 3 : `L+` strict)

Alignés sur la discipline sans séparateur d’`$acc op` : **ni `$a`, ni second `$e`, ni modifieur externe d’étiquette**.

| Propriété | Règle |
| :--- | :--- |
| **Syntaxe** | `$prc L+ <cible>` (tête, `B - A`) · `$poc L+ <cible>` (queue, `A - B`) |
| **Étiquette `L+`** | Chaîne **strictement lexicale** (1 ou plusieurs lexèmes nus de `L`). Aucun `$keyword`, aucun déictique (`$me`, `$you`, `$t`), aucun `$wh`, aucun `$oth`/`$prv`, aucun `$q`. Composition libre dans `L+` (`condition`, `condition xor`, `cause seule`, `cause directe`, `concession forte`…) |
| **Séparateur / clôture** | **Pas de `$a`** après `L+` · **Pas de second `$e`** (chaque `<cible>` commence par une particule de `P` et s’auto-délimite en LL(1)) |
| **Cibles `<cible>` admises** | 1. **Prédication** : `( $prm … )* $v–$isvo … $e` (ou `$ate`), suivie éventuellement de `$pom …` (portant sur `B`)<br>2. **Acte formulaire** : `( $prm … )* $z <lexème>`, suivi éventuellement de `$pom …` (portant sur `g_z`)<br>3. **Rappel de contexte** : `$lst $ctx <clé>` *(sans `$prm` avant ni `$pom` après)* |
| **Cibles / usages exclus** | Nominaux nus (`$prc temps matin froid` → utiliser `$prm`) · `$acc` à l’intérieur de `$prc`/`$poc` · imbrication `$prc` dans `$prc` ou `$poc` dans `$poc` · `$prm` devant `$poc` (pas de modification externe de `L+`) |
| **Cibles centrales `A`** | Prédication `$v`–`$isvo` (y compris `$isvo … $opnmy … $cls`), acte `$z`, ou réponse `$ans … $e` (si boîtable) |
| **Orientation & isolation** | Arc uniforme **`A --[L+]--> B`**, que le connecteur soit en tête (`$prc`) ou en queue (`$poc`). Les arcs internes de `B` restent **isolés factuellement** du contexte assertif parent (`han` / `ctx_k`), tandis que la pile LIFO `($oth, $prv)` demeure globale (saillance discursive) |
| **Parallélisme** | Tous les `$prc` et `$poc` d’une même séquence s’accrochent directement à `central_anchor` (`A`) |

> **Rappel d’ordonnancement avec `$abo` :** ne pas intercaler `$abo` entre une `pending_pre` non vide et sa cible `A` ; `$abo` se place toujours **avant** `$prm` / `$prc`.

---

## 3. Contrat VM vs `E_sem` : le cas de `xor`, `ou` et des arcs frères

La Machine Virtuelle **ne fait ni logique ni sémantique** : elle demeure strictement aveugle au lexique de `L`.

* **Ce que produit la VM :** pour chaque `$prc L+ B` ou `$poc L+ B`, un arc binaire `A --[L+]--> B` horodaté `@t_k`, dont l’étiquette conserve la chaîne ordonnée `L+` (ex. `[condition, xor]`, `[cause, seule]`). Elle ne crée aucune hyperarête ni aucun nœud de regroupement implicite.
* **Ce que traite `E_sem` :** l’interprétation pragmatique et logique des étiquettes `L+` entre arcs frères attachés à `A` :
  * deux `$prc condition` parallèles s’interprètent selon le contexte (typiquement conjonction $(P \land N) \to R$) ;
  * deux `$prc condition xor` (ou `condition ou`) signalent à `E_sem` un **regroupement disjonctif** sur les prémisses sœurs de `A` (`xor` : exclusif / parité vs « exactement un » au-delà de 2 clauses) ;
  * un `$prm` placé *avant* `$prc` (ex. `$prm question $prc condition …`) conserve son `@t_k` antérieur, signalant à `E_sem` une portée large possible sur la relation `(B - A)`.
* **Limite structurelle assumée (et échappatoire) :** tant que la sortie reste un graphe binaire plat, deux groupes disjonctifs *distincts* attachés au même `A` (ex. `(P xor N) et (V xor G) -> R`) se confondent en 4 arcs frères. Pour ces cas rares exigeant des nœuds de regroupement explicites, on passe par **`$opn <clé>` + `$acc` interne + `$cls <clé>`**, puis **`$prc`/`$poc L+ $lst $ctx <clé>`**.

---

## 4. Mécanique VM et auto-réparation (`$fix`)

### 4.1. Automate d’état (un seul niveau de connecteur ouvert)

Grâce à l’interdiction d’imbriquer `$prc` / `$poc`, la VM n’a besoin que d’**un unique registre `open_conn`** (pas de pile récursive de connecteurs) :

```text
État par cadre actif (sauvegardé/restauré par SavedFrame lors d’$opn / $opnmy) :
  pending_pre    : liste ordonnée de Mod(tokens, @t_k) | LinkPre(labels_L, node_B, @t_k)
  central_anchor : NodeId | null          // boîte A courante (ancre des $poc parallèles)
  last_target    : NodeId | null          // dernière boîte close (A, ou B hors $lst $ctx)
  open_conn      : null | OpenConn{ kind ∈ {PRC, POC}, labels_L, saved_pending_pre }

À $prm <chaîne_nom> :
  ajouter Mod(<chaîne_nom>, @t_k) à pending_pre

À $prc L+ :
  vérifier open_conn == null (sinon ERREUR : imbrication interdite)
  open_conn ← OpenConn{ PRC, L+, pending_pre }
  pending_pre ← []                        // isolé pour d’éventuels $prm locaux sur B

À $poc L+ :
  vérifier open_conn == null (sinon ERREUR : imbrication interdite)
  vérifier pending_pre est vide (sinon ERREUR : $prm interdit devant $poc)
  vérifier central_anchor != null (sinon ERREUR : pas de cible A)
  open_conn ← OpenConn{ POC, L+, [] }
  pending_pre ← []                        // isolé pour d’éventuels $prm locaux sur B

Si open_conn != null et prochain jeton == $lst :
  exiger $lst $ctx <clé> et pending_pre vide (sinon ERREUR)
  node_B ← resolve_ctx(<clé>)
  clore open_conn :
    si PRC : ajouter LinkPre(labels_L, node_B, @t_k) à saved_pending_pre ; pending_pre ← saved_pending_pre
    si POC : émettre arc central_anchor --[labels_L]--> node_B (@t_k)
  last_target ← null                      // interdit $pom juste après un contexte clos rappelé
  open_conn ← null

À l’ouverture de X ($v–$isvo, $z, ou $ans boîtable) :
  attacher pending_pre (dans l’ordre @t_k) sur X ; vider pending_pre
  si open_conn == null :                  // X est une nouvelle proposition centrale A
    central_anchor ← X
    (pour $isvo … $opnmy : attacher pending_pre et fixer central_anchor AVANT d’empiler SavedFrame)

À la fermeture de X ($e / $ate, ou fin de $z <lexème>) :
  si open_conn != null :                  // X est la cible auxiliaire B
    clore open_conn :
      si PRC : ajouter LinkPre(labels_L, X, @t_k) à saved_pending_pre ; pending_pre ← saved_pending_pre
      si POC : émettre arc central_anchor --[labels_L]--> X (@t_k)
    last_target ← X                       // autorise $pom visant B
    open_conn ← null
  sinon :                                 // X est A
    last_target ← X

À $pom <chaîne_nom> :
  vérifier open_conn == null et last_target != null (sinon ERREUR)
  attacher Mod(<chaîne_nom>, @t_k) sur last_target
```

### 4.2. Comportement d’`$opnmy` en position de queue

* Un `$prm` ou `$prc` placé **avant `$isvo`** s’attache à `A` (`dire`) dès l’ouverture d’`$isvo` et ne fuit pas dans `ctx_k`.
* À l’intérieur de `ctx_k`, `(pending_pre, central_anchor, last_target, open_conn)` repartent à vide.
* À **`$cls`**, la restauration de `SavedFrame` rend à `central_anchor` et `last_target` la boîte **`A`** (`dire`) : un `$pom` ou `$poc` posé après `$cls` qualifie donc l’acte d’énonciation `A`, jamais la citation.

### 4.3. Comportement de `$fix` (reprise complète de l’unité)

Conformément à la règle d’annulation atomique de l’unité en cours ou juste terminée :

| Situation | Effet de `$fix` |
| :--- | :--- |
| **`$prm temps matin $fix`** | Marque **toute** l’unité `$prm temps matin` en `slip` et la retire de `pending_pre` (pas de `$prm temps` orphelin) |
| **`$z merci $pom trop beaucoup $fix`** | Marque **toute** l’unité `$pom trop beaucoup` en `slip` et retire son lien ; `$z merci` reste intact |
| **`$prc condition $fix`** *(avant `B`)* | Annule l’ouverture `open_conn` et restaure `saved_pending_pre` |
| **`$prc condition $v pleuvoir $fix`** *(pendant `B`)* | Annule l’unité active la plus interne (`$v pleuvoir` → `slip`) ; `open_conn` (`$prc condition`) reste ouvert pour la reprise (`$v neiger $e`) |
| **`$prc condition $v pleuvoir $e $fix`** *(après clôture de `B`)* | Retire tout le `$prc condition pleuvoir` de `pending_pre` (et marque son arc `slip`) |
| **`$prc condition $v pleuvoir $e $vs rester $ate $fix`** | Recommandation orale : marque `A` (`rester`) en `slip` en **conservant** `pending_pre` (permet « S’il pleut, je reste — non, je sors ! ») |

*(Même logique sur `$poc` : `$fix` pendant `B` annule seulement la prédication interne `B` ; `$fix` juste après la clôture de `B` invalide tout le lien `$poc`.)*

---

## 5. Exemples commentés

### 5.1. `$prm` / `$pom` (alignés sur `$x ... $e` sans `$q`)

```text
$prm temps matin froid $vs rester $ate                     # 7 mots — chaîne nominale pure (sans $a ni $e)
$prm temps matin $me $vs rester $ate                       # 7 mots — déictique $me (sous réserve de la règle possessive)
$prm temps $oth matin $vs rester $ate                      # 7 mots — gestion de pile LIFO
$z merci $pom cause $you                                   # 5 mots — déictique $you en queue
$prm question $sv $you $a payer $e $pom moyen $wh          # 10 mots — « Comment payez-vous ? » (boulangerie R4 v4)
```

### 5.2. Connecteurs `$prc` / `$poc` simples et parallèles

```text
# Condition simple (8 mots, ni $a ni second $e)
$prc condition $v pleuvoir $e $vs rester $ate

# Parallèles en queue avec nuance L+ et $pom sur A puis sur B1 (20 mots)
# « Je reste peut-être — uniquement parce qu’il pleut fort — même si Pierre vient. »
$vs rester $ate $pom doute $poc cause seule $v pleuvoir $e $pom fort $poc concession $sv Pierre $a venir $e
```
* Trace : `central_anchor = rester` · `$pom doute` → `rester` · `rester --[cause, seule]--> pleuvoir` · `$pom fort` → `pleuvoir` (`last_target`) · `rester --[concession]--> venir` (revient à `central_anchor`).

### 5.3. Portée des `$prm` / `$pom` autour de `$prc`

```text
$prm question $prc condition $v pleuvoir $e $sv $you $a rester $e   # 12 mots — portée large (avant $prc)
$prc condition $prm fort $v pleuvoir $e $vs rester $ate             # 10 mots — $prm interne sur B (pleuvoir)
$prc condition $v pleuvoir $e $pom fort $vs rester $ate             # 10 mots — $pom sur B (pleuvoir, déjà clos)
$prc condition $v pleuvoir $e $prm vite $vs rester $ate             # 10 mots — $prm étroit sur A (rester)
```

### 5.4. Météo : répétition rythmique vs `$opn` + `$acc` externe

```text
# Option courante — Approche 3, répétition rythmique (15 mots, parallélisme plat)
$prc condition xor $v pleuvoir $e $prc condition xor $v neiger $e $vs rester $ate

# Option explicite — $acc hors de $prc via contexte clos (22 mots, hyperarête réifiée)
$opn meteo $acc xor $v pleuvoir $e $acc xor $v neiger $e $cls meteo $prc condition $lst $ctx meteo $vs rester $ate

# Cas limite (2 groupes xor distincts sur le même A : 41 mots, pas de fusion en 4-aire)
$opn eau $acc xor $v pleuvoir $e $acc xor $v neiger $e $cls eau
$opn air $acc xor $v venter $e $acc xor $v grêler $e $cls air
$prc condition $lst $ctx eau $prc condition $lst $ctx air $vs rester $ate
```

### 5.5. Acte formulaire `$z` en cible `A` et en cible `B`

```text
$z merci $poc cause $vso aider $a $you $ate                # 9 mots — $z en position A
$sv Marie $a sourire $e $poc suite $z bonjour              # 9 mots — $z en position B
$sv Marie $a sourire $e $poc suite $z merci $pom beaucoup  # 11 mots — $pom vise g_z (merci)
```

### 5.6. Intégration avec `$opnmy` en position de queue (31 mots)

```text
$prm temps hier $isvo $me $a fille $me $a dire $a $opnmy
$prm ordre $vsoi acheter $a $you $a $oth croissant chaud $ate
$cls
$poc cause $sv fille $a partir $e
```
* `temps hier` qualifie `dire` (`A`) ; `ordre` qualifie `acheter` (`ctx_1`) ; après `$cls`, `$poc cause` se rattache à `dire` (*« Hier, ma fille m’a dit “Achète-moi un autre croissant chaud !” parce qu’elle partait »*).

### 5.7. Auto-réparation `$fix`

```text
$prm temps matin $fix $prm temps soir $vs rester $ate                          # efface tout « $prm temps matin »
$z merci $pom trop beaucoup $fix $pom beaucoup                                 # efface tout « $pom trop beaucoup »
$prc condition $fix $prc temps hier $vs rester $ate                            # annule $prc condition avant B
$prc condition $v pleuvoir $fix $v neiger $e $vs rester $ate                   # annule pleuvoir ; garde $prc condition
$prc condition $v pleuvoir $e $fix $prc condition $v neiger $e $vs rester $ate # annule tout « $prc condition pleuvoir »
```

### 5.8. Formes rejetées (contrôle LL(1))

```text
$prc temps matin froid                                         # REJET : cible nominale (utiliser $prm temps matin froid)$vs rester $ate$prm seulement $poc cause$v pleuvoir $e       # REJET : $prm interdit devant $poc$prc condition $prc temps$v matin $e$v pleuvoir $e$vs rester $ate # REJET : imbrication $prc dans $prc$prc condition $lst$ctx meteo $pom doute$vs rester $ate      # REJET : $pom interdit après $lst$ctx
$prc condition$prm doute $lst$ctx meteo $vs rester$ate      # REJET : $prm interdit avant$lst $ctx$prm question $abo billet$sv $you$a vouloir $ate             # REJET : $abo intercalé entre $prm et A$prm temps $q matin$e $vs rester$ate                         # REJET : $q exclu de$prm
$prc condition$acc xor $v pleuvoir$e $vs rester$ate         # REJET : $acc exclu de$prc
```

---

## 6. Points restant à formaliser

1. **Possessif / qualification déictique (`fille $me`, `matin $me`) :** définir la règle formelle d’admission de `$me`, `$you`, `$t` (et `$l1`–`$l3`) en position de qualificatif dans `$x ... $e` (étiquette d’arc et interaction avec `($oth, $prv)`), héritée automatiquement par `$prm` / `$pom`.
2. **Noms propres dans `$prm` / `$pom` (ex. `$prm lieu maison Marie`) :** préciser si `Marie` se résout au nœud référentiel existant sur le Tableau Noir ou reste un qualificatif lexical pur.
3. **Priorité `$prm` vs `$pom` entourant simultanément `A`** (`$prm question $sv Pierre $a venir $e $pom vite`) : confirmer la délégation à `E_sem` vs une priorité de couche fixe (`$pom` interne, `$prm` externe).
4. **Règle d’accès aux référents mentionnés dans `B` :** confirmer si la pile LIFO globale reste librement accessible après la fin d’une conditionnelle (vs contrainte d’accessibilité à la DRT).
5. **Reprise après `$fix` sur `A` précédé de `$prc`** : valider définitivement la conservation de `pending_pre` en cas d’annulation de `A`.