# Nuudiri : collections préfixées (`$agg`, `$set`, `$seq`), qualification `$x ... $e` et périmètre de `($oth, $prv)`

> *Statut : Mémo autonome de spécification — aligne `$agg`, `$set` et `$seq` en opérateurs préfixés répétés (sur le modèle d’`$acc`), précise les mots autorisés dans `$x ... $e` (hiérarchie plate à deux étages, « pas de Lisp caché »), et formalise le périmètre pragmatique, sémantique et syntaxique de `($oth, $prv)` ainsi que la règle d’instanciation des positions hors-cible. Met à jour `nuudiri--notes-vm-prm-pom-prc-poc.md` sur l’exclusion de `$oth` / `$prv` hors des arguments de discours.*

> **Licence :** Nuudiri, une langue construite. Copyright (C) 2015-2026 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) — Licence Creative Commons BY-NC-SA. ![](../pictures/CC-BY-NC-SA.png)

---

## 1. Collections préfixées : `$agg`, `$set` et `$seq` (alignées sur `$acc`)

### 1.1. Décision et principe d’uniformité

Les anciens opérateurs infixes `$set`, `$seq` et `$agg` sont convertis en **opérateurs préfixés répétés**, alignés sur `$acc`. Le noyau du Nuudiri ne comporte ainsi plus d’opérateur infixe : chaque constructeur annonce sa nature dès le premier mot, ce qui supprime le remballage rétroactif du premier opérande lors de la lecture *streaming* par la Machine Virtuelle (VM).

| Opérateur | Domaine | Syntaxe (répétée) | Étiquette `op` | Condition d’arrêt LL(1) |
| :--- | :--- | :--- | :---: | :--- |
| **`$acc`** *(rappel)* | Propositions | `$acc op prop` | 1 lexème nu (`L`) | Changement de tête (hors `$acc`), `$cls` ou fin de tour |
| **`$agg`** | Actants | `$agg op actant` | 1 lexème nu (`L`) | Séparateur de slot (`$a`, `$e`, `$ate`) ou ouvrante hors `$agg` |
| **`$set`** | Actants *(non ordonné)* | `$set actant` | Aucune | Idem (`$a`, `$e`, `$ate`, ou ouvrante hors `$set`) |
| **`$seq`** | Actants *(ordonné)* | `$seq actant` | Aucune | Idem (`$a`, `$e`, `$ate`, ou ouvrante hors `$seq`) |

* **Partition nette :** `$acc` est strictement dédié aux propositions ; `$agg` (comme `$set` et `$seq`) est strictement dédié aux actants.
* **Pourquoi `op` d’`$agg` est limité à un unique lexème nu (sans `$a`) :**
  * Contrairement à `$prc` / `$poc` (où les cibles commencent toutes par une particule `$v`–`$isvo`, `$z` ou `$lst`), un actant commence généralement par un lexème `L` (`pomme`, `baguette`). Sans séparateur, le parseur LL(1) exige donc un `op` de longueur fixe `1` : le premier lexème après `$agg` est toujours `op`, et le second ouvre l’actant.
  * Introduire `$a` dans `$agg` entrerait en collision avec le séparateur de slots actanciels des prédicats (`$vso manger $ata $agg tas pomme $a poire $e`) et imposerait un `$e` fermant supplémentaire. *(Une micro-pause orale après `op` aide simplement à distinguer `tas pomme` d’un groupe nominal nu.)*

### 1.2. Contraintes structurelles (« pas de Lisp caché »)

* **Singleton admis :** un lot à un seul membre (`$set baguette`, `$vso avoir $ata $agg tas pomme $e`) est syntaxiquement valide, exactement comme un `$acc` isolé.
* **Aucun mélange plat :** interdit de mélanger `$set`, `$seq` et `$agg` à l’intérieur d’un même slot sans clause dédiée.
* **Homogénéité d’`op` dans `$agg` :** interdit de combiner `$agg op1 ... $agg op2` avec `op1 != op2` dans une même collection. Vérifier l’égalité exacte des chaînes `op1` et `op2` **préserve l’aveuglement lexical de la VM** (aucune consultation du dictionnaire requise).
* **Imbrication d’un `$x ... $e` comme membre :** admise. Le `$e` interne referme la qualification `$x`, tandis que le `$e` externe referme la prédication englobante :
  ```text
  $vso vouloir $ata $set $x baguette cuite bien $e $set $oth baguette blanche $e $e   # 15 mots
  ```
* **Auto-réparation (`$fix`) :** conformément à la règle générale (*annulation de la construction en cours ou juste terminée*), **`$set x $set y $fix` invalide l’ensemble du `$set`** (`slip`), et non uniquement `y`. *(La même règle s’applique à `$seq` et `$agg` ; voir §6 pour le cas d’un `$x` ouvert à l’intérieur d’un membre.)*
* **Épinglage par locus (`$l1`–`$l3`) :** le locus s’attache à la construction active la plus interne :
  * `$set baguette $l1` → épingle **le `$set` entier** (dont `baguette` est membre) ;
  * `$set baguette $set croissant $l1` → épingle le lot `{baguette, croissant}` ;
  * `$set $x baguette $l1 $e $set croissant` (7 mots) → épingle le membre **`baguette` seul**, car la construction active est `$x`.

### 1.3. Impact exact sur le dialogue chez la boulangère (`v4` → `v4.1`)

Seules les trois occurrences de `$set` (en `R1`, `R2` et `R4`) prennent chacune `+1` mot de `P` :

```text
# R1 ligne 3 (11 -> 12 mots)
$vso vouloir $ata $set baguette cuite bien $set $oth baguette blanche $e

# R2 ligne 3 (8 -> 9 mots)
$vso avoir $ata $set baguette $set croissant chaud $e

# R4 ligne 1 (5 -> 6 mots)
$abo $set baguette $set $prv croissant
```

* **Bilan chiffré :** `135` → **`138` mots** (`R1` = 19, `R2` = 29, `R3` = 32, `R4` = 29, `R5` = 16, `R6` = 13), répartis en **`88 P / 50 L`** (~63,8 % de `P`) et **`124` utiles / `14` ratés** (`0` locus). En `R4`, l’auditeur sait dès le deuxième mot (`$abo $set`) que `topic` va recevoir un ensemble.

---

## 2. Qualification nominale `$x ... $e`

### 2.1. Hiérarchie plate à deux étages

Pour éviter toute récursivité mutuelle (`$set` → `$x` → `$set` → `$x`…), les collections sont **exclues** de `$x ... $e`. La structure reste strictement stratifiée en deux étages :

1. **Étage slot :** un terme unique **ou** une collection (`$set`, `$seq`, `$agg op`).
2. **Étage terme :** un terme nu **ou** une qualification `$x <tête> ($q <chaîne>)* $e`, où chaque `$q` ouvre une branche plate rattachée à la tête (pas de sous-`$q`).

### 2.2. Inventaire des jetons admis et exclus dans `$x ... $e`

| Catégorie | Jetons | Statut dans `$x ... $e` | Rôle et remarques |
| :--- | :--- | :---: | :--- |
| **Lexique** | `L` | **Admis** | Tête `m1`, qualificatifs `m2+`, nombres, noms propres |
| **Déictiques & thème** | `$me`, `$you`, `$t` | **Admis** | Tête (`$x $me fatigué $e`) ou qualificatif (`fille $me`, à formaliser : §6) |
| **Interrogatif** | `$wh` | **Admis** | Cible interrogative (`$x croissant nombre $wh $e`) |
| **Pile LIFO** | `$oth`, `$prv` | **Admis en tête uniquement** | Précède `m1` quand `m1 ∈ L` **et** que `$x ... $e` est en position d’argument de discours (§3) |
| **Loci** | `$l1`, `$l2`, `$l3` | **Admis** *(à départager)* | Épinglage (écriture) vs référence/qualificatif (lecture) — §6 |
| **Rappel / promesse de locus** | `$lst $l1`–`$l3`, `$new $l1`–`$l3` | **À trancher** | `$lst $l1` utile si `$l1` nu ne suffit pas ; `$new` plutôt en niveau slot |
| **Ramification plate** | `$q` | **Admis** | Nouvelle branche rattachée à la tête `m1` *(exclu de `$prm` / `$pom`)* |
| **Auto-réparation** | `$fix` | **Transversal** | Annule la construction `$x ... $e` en cours |
| **Collections** | `$set`, `$seq`, `$agg` | **Exclus** | Préserve la stratification à deux étages (« pas de Lisp caché ») |
| **Autres particules de `P`** | `$v`–`$isvo`, `$z`, `$abo`, `$ans`, `$acc`, `$prm`, `$pom`, `$prc`, `$poc`, `$opn`, `$opnmy`, `$cls`, `$ins`, `$lst $ctx`, `$ctx`, `$a`, `$ata`, `$ate` | **Exclus** | Hors registre nominal (pas de relative enchâssée ; `$lst $ctx` reste macro) |

> **Mise à jour d’alignement avec `nuudiri--prm-pom-prc-poc.md` :** les modifieurs périphériques **`$prm` et `$pom`** héritent de cet inventaire nominal, **privé de `$q`**, **privé de `$lst $ctx`** et — conséquence directe de la section 3 ci-dessous — **privé de `$oth` et `$prv`**.

### 2.3. Qualifier un contenant global sans récursivité

Puisque `$set` / `$agg` sont interdits dans `$x ... $e`, on qualifie un lot global (*« un gros tas composé de pommes et de poires »*) soit par des branches `$q` en langue nominale, soit par une prédication dédiée :

| Formulation | Mots | `gros` porte sur le tas ? | Membres suivis en pile LIFO ? | Remarque d’usage |
| :--- | :---: | :---: | :---: | :--- |
| **`$agg tas pomme $agg tas poire`** | **6** | Non | Oui | Lot simple en position d’actant |
| **`$x tas gros $q contenant pomme $q contenant poire $e`** | **10** | **Oui** | Non *(qualificatifs)* | SN compact et rythmique (`contenant` précis en spécification ; `avec` admis en usage idiomatique de `L`) |
| **`$vso contenir $a tas gros $a $set pomme $set poire $e`** | **11** | **Oui** | **Oui** | À préférer dès qu’il faut reprendre ou distinguer ensuite les membres individuellement |

---

## 3. Cibles de `($oth, $prv)` et instanciation des positions hors-cible

### 3.1. Fondement pragmatique et sémantique : continuité vs nouveauté

Le mécanisme `($oth, $prv)` instaure un **défaut de continuité** :
* un lexème **`L` nu** reprend par défaut l’occurrence déjà saillante (sommet de la pile LIFO) ;
* **`$oth L`** doit être énoncé pour ouvrir une nouvelle occurrence ;
* **`$prv L`** lit l’avant-dernière occurrence sans réordonner la pile.

Ce défaut n’est économiquement et cognitivement pertinent que pour les **référents de discours persistants** — des entités auxquelles l’auditeur associe une fiche mentale suivie d’une phrase à l’autre (*la baguette cuite*, *la baguette blanche*, *le croissant*). Partout ailleurs, c’est soit la **nouveauté** qui constitue la norme, soit l’absence totale de statut d’individu :

* **Verbes (`$v`–`$isvo`) — défaut de nouveauté et anti-collision :** un récit progresse normalement par des événements *nouveaux*. Dans *« Pierre a mangé hier. Pierre a mangé demain. »*, les modificateurs et réparations exigent deux nœuds d’événement distincts `e_1` et `e_2` portant `lex = manger`. Exiger `$oth` devant chaque verbe serait contre-intuitif et, comme les lexèmes de `L` sont invariables, partager la pile entre noms et verbes provoquerait des collisions d’homophones (*un travail* / *travailler*).
* **Actes formulaires (`$z L`) — force performative :** un `$z bonjour` ou `$z merci` accomplit un acte social *ici et maintenant* sans désigner d’objet reprenable. Dans la boulangerie, le `$z bonjour` de la boulangère (`R2`) ne reprend pas celui du client (`R1`) : il exécute une salutation distincte (`g_z` neuve).

### 3.2. La règle unifiée : « argument de discours »

> **Périmètre de `($oth, $prv)` :** les opérateurs `$oth` et `$prv` (ainsi que la reprise implicite par défaut sur `L` nu) s’appliquent **exclusivement à la tête lexicale `m1`** (`m1 ∈ L`) d’un terme placé dans l’une des trois positions suivantes :
> 1. un **slot actanciel** d’une prédication `$v`–`$isvo` (terme nu, `$x m1 ... $e`, ou membre d’un `$set` / `$seq` / `$agg op`, hors `op`) ;
> 2. le **thème** introduit par **`$abo`** ;
> 3. la **réponse** introduite par **`$ans`**.

Si `m1` est une particule-pointeur (`$me`, `$you`, `$t`, `$l1`–`$l3`, `$wh`), celle-ci suit sa propre règle de résolution et échappe à `($oth, $prv)`.

| Position du lexème `L` | Cible `($oth, $prv)` ? | Justification pragmatique / sémantique | Comportement de la VM |
| :--- | :---: | :--- | :--- |
| **Actant** (`$v`–`$isvo`, membre de `$set`/`$seq`/`$agg`) | **Oui (`m1`)** | Entités suivies et distinguées au fil du discours | Pile LIFO `($oth, $prv)` |
| **Thème** (`$abo`) | **Oui (`m1`)** | Position anaphorique typique (ex. `R4` : `$abo $set baguette $set $prv croissant`) | Pile LIFO `($oth, $prv)` |
| **Réponse** (`$ans`) | **Oui (`m1`)** | Peut sélectionner une entité connue (`$ans $prv croissant $e`) ou apporter du neuf | Pile LIFO `($oth, $prv)` |
| **Verbe** (`$v`–`$isvo`) | **Non** | Événement asserté ; défaut = nouveauté | **Nouvelle instance d’événement `e_k`** |
| **Acte formulaire** (`$z L`) | **Non** | Performative immédiate, non référentielle | **Nouvelle boîte d’acte `g_z`** |
| **Qualificatifs internes** (`m2+`, branches `$q`) | **Non** | Arrière-plan descriptif (propriétés, substances génériques : *chaud*, *contenant pomme*) | **Nouvelle annotation / occurrence locale** |
| **Modifieurs périphériques** (`$prm`, `$pom`) | **Non** | Cadrage adverbial, modal ou circonstanciel (`m1` nomme souvent un rôle, ex. `temps`) | **Nouvelle occurrence locale de modificateur** |
| **Opérateurs** (`op` d’`$acc`, `$agg`, `$prc`, `$poc`) | **Non** | Lois de combinaison ou étiquettes relationnelles (`xor`, `cause`, `tas`) | **Étiquette d’arc / loi** *(pas un nœud d’entité)* |
| **Clés de contexte** (`$opn`, `$cls`, `$lst $ctx`) | **Non** | Scènes nommées indexées explicitement | **Table dédiée des contextes** *(lookup pour `$lst $ctx`)* |

### 3.3. Nuance en trois sous-cas pour les positions hors-cible

La formule *« hors-cible ⇒ toujours nouveau »* se précise en trois comportements distincts pour éviter toute ambiguïté dans la spécification :

1. **Nouvelle instance automatique :** verbes (`$v`–`$isvo` → `e_k`), actes formulaires (`$z L` → `g_z`) et lexèmes de qualification ou de modification (`m2+`, `$q`, `$prm`, `$pom`) produisent **systématiquement** une instance neuve, sans consulter ni alimenter la pile LIFO lexicale.
2. **Exception des pointeurs explicites :** lorsqu’une particule de pointeur (`$me`, `$you`, `$t`, `$l1`–`$l3` en lecture, `$wh`) apparaît en position hors-cible (ex. `fille $me`, `$pom moyen $wh`, `$z merci $pom cause $you`), elle continue de désigner son référent explicite (ou l’inconnu `$wh`) sans passer par `($oth, $prv)`.
3. **Non-entités et rappels de table :** un opérateur `op` (`condition`, `xor`, `tas`) est une étiquette d’arc ou de loi (jamais un nœud d’entité). Une clé `<clé>` après **`$lst $ctx`** retrouve un contexte **existant** dans le répertoire des contextes — elle n’en crée pas un nouveau.

### 3.4. Conséquences pratiques et compromis assumés

* **Sur `$prm` / `$pom` :** `$prm temps $oth matin` est désormais **rejeté** (cela résout le conflit entre rôle `m1 = temps` et nom `m2 = matin`). Pour opposer deux matins distincts, on promeut le moment au rang d’actant dans une clause (`$prc temps $sv $oth matin $a arriver $e`, 8 mots).
* **Sur les contenus dans `$q` (`$x tas gros $q contenant pomme $q contenant poire $e`) :** `pomme` et `poire` ne sont pas poussées sur la pile LIFO ; on ne peut donc pas reprendre juste après « la pomme » par un simple `pomme` sans l’avoir d’abord introduite comme actant.
* **Sur les noms propres en `m2+` (`maison Marie`) :** `Marie` reste un qualificatif lexical local, sans lien implicite vers un nœud `Marie_1` existant.
* **Compromis léger sur `$ans` et les mesures :** `$ans carte $e` étant cible de `($oth, $prv)`, une réponse neuve homonyme d’une entité encore saillante sur la pile demande `$ans $oth carte $e`. De même, en position actancielle (`R4`), un montant comme `euro 5` suit la pile (`$oth euro 5` contourne `euro 6` en `slip`). C’est un compromis modeste qui évite de faire classer les lexèmes (« comptable » / « mesure ») par la VM.

---

## 4. Esquisse opérationnelle côté VM

```text
Parsing d’un slot actanciel (ou de $abo / $ans) :
  si prochain jeton ∈ {$set, $seq, $agg} :
    kind ← jeton ; op_ref ← null ; membres ← []
    tant que prochain jeton == kind :
      consommer kind
      si kind == $agg :
        lire lexème nu op ∈ L (ERREUR si absent ou particule)
        si op_ref == null : op_ref ← op
        sinon vérifier op == op_ref (égalité exacte ; sinon ERREUR : op hétérogène)
      lire membre ← lire_terme(est_arg_discours = true)
      ajouter membre à membres
    (interdire l’enchaînement immédiat par un autre opérateur ∈ {$set, $seq, $agg} \ {kind})
    si suivi d’un locus $l_k (écriture) : épingler le nœud collection à $l_k
    retourner Collection(kind, op_ref, membres)
  sinon :
    retourner lire_terme(est_arg_discours = true)

lire_terme(est_arg_discours) :
  si prochain jeton == $x :
    consommer $x
    tête ← lire_tête(est_arg_discours)
    branches ← []
    tant que prochain jeton == $q :
      consommer $q
      lire chaîne de (L | $me | $you | $t | $wh | $l1–$l3 lecture)   // sans $oth/$prv/$set/$seq/$agg
      instancier chaque lexème de la chaîne comme qualification neuve
    consommer $e
    retourner tête (annotée)
  sinon :
    retourner lire_tête(est_arg_discours) (+ éventuels qualificatifs m2+ neufs)

lire_tête(est_arg_discours) :
  si jeton ∈ {$oth, $prv} :
    vérifier est_arg_discours == true (sinon ERREUR)
    lire m1 ∈ L (ERREUR si particule)
    résoudre sur pile LIFO ($oth = nouvelle instance poussée ; $prv = rang 2 sans réordonner)
  sinon si jeton ∈ L :
    si est_arg_discours : résoudre sommet de pile LIFO (ou créer & pousser si pile vide)
    sinon : créer nouvelle instance locale (hors pile LIFO)
  sinon si jeton ∈ {$me, $you, $t, $wh, $l1–$l3} :
    résoudre selon la règle propre du pointeur (hors pile LIFO)
```

---

## 5. Exemples commentés

### 5.1. Formes valides

```text
# Collections préfixées (sans remballage rétroactif)
$set pomme $set poire                                                  # 4 mots — ensemble simple
$agg tas pomme $agg tas poire                                          # 6 mots — agrégat typé (op répété identique)
$vso avoir $ata $agg tas pomme $e                                      # 7 mots — singleton valide
$vso vouloir $ata $set baguette cuite bien $set $oth baguette blanche $e # 12 mots — boulangerie R1
$vso vouloir $ata $set $x baguette cuite bien $e $set $oth baguette blanche $e $e # 15 mots — $x membre d’un $set

# Épinglage de locus ($l1 sur la construction la plus interne)
$set baguette $set croissant $l1                                       # épingle le lot {baguette, croissant}
$set $x baguette $l1 $e $set croissant                                 # 7 mots — épingle baguette seule

# Qualification nominale plate et contenant global
$x tas gros $q contenant pomme $q contenant poire $e                   # 10 mots — pomme/poire hors pile LIFO
$x $oth baguette blanche $e                                            # 5 mots — $oth sur m1 (en position d’actant)
$x $me fatigué $e                                                      # 4 mots — tête pointeur ($me)

# Périmètre ($oth, $prv) et hors-cibles
$z bonjour                                                             # 2 mots — nouvelle boîte g_z à chaque occurrence
$ans $prv croissant $e                                                 # 4 mots — $ans est une cible de ($oth, $prv)
$ans $oth carte $e                                                     # 4 mots — réponse neuve malgré une carte sur la pile
$prc temps $sv $oth matin $a arriver $e                                # 8 mots — promu en actant pour utiliser $oth
$z merci $pom cause $you                                               # 5 mots — pointeur explicite admis en hors-cible
$prm question $sv $you $a payer $e $pom moyen $wh                      # 10 mots — $wh admis dans $pom
```

### 5.2. Formes rejetées

```text
pomme $set poire                                                       # REJET : $set n’est plus infixe
$vso manger $ata $agg tas pomme $a poire $e                            # REJET : pas de séparateur $a dans $agg
$agg tas pomme $agg panier poire                                       # REJET : op hétérogène (tas != panier)
$set pomme $seq poire                                                  # REJET : mélange plat $set / $seq
$x tas gros $q $set pomme $set poire $e                                # REJET : collection exclue de $x ... $e
$x tas gros $q $oth pomme $e                                           # REJET : $oth exclu des branches $q / m2+
$prm temps $oth matin                                                  # REJET : $oth/$prv exclus de $prm / $pom
$z $oth bonjour                                                        # REJET : $z hors périmètre ($oth, $prv)
$sv $oth manger $ata pomme $e                                          # REJET : verbe hors périmètre ($oth, $prv)
$vso manger $ata $set pomme $set poire $fix                            # $fix annule tout le $set (pas seulement poire)
```

---

## 6. Points restant à formaliser

1. **Qualification déictique / possessive (`fille $me`, `matin $me`) :** préciser l’étiquette d’arc générée lorsque `$me`, `$you` ou `$t` occupent une position de qualificatif dans `$x ... $e` (et dans `$prm` / `$pom`). 2. **Désambiguïsation écriture / lecture des loci `$l1`–`$l3` :** départager explicitement `$l1` en **épinglage** (ex. `$set baguette$l1`) et `$l1` en **qualificatif** (ex. *« la baguette de `$l1` »*), ainsi que la pertinence d’admettre `$lst$l1`–`$l3` dans `$x ... $e`. 3. **`$fix` à l’intérieur d’un membre `$x` d’un `$set` :** trancher entre annuler le `$x` le plus interne (`$set x $set$x y z $fix` conserve `$set x`) ou tout le `$set`. 4. **Règle d’homogénéité sur les membres répétés d’un `$set` / `$agg` et reprise `$l1` de verbes / scènes :** vérifier lors du chantier « contextes » comment `$l1`–`$l3` coexistent avec `$opn` / `$cls` / `$lst$ctx` pour la reprise d’événements.
5. **Noms propres référentiels en `m2+` (`maison Marie`) :** confirmer définitivement l’absence de liaison automatique vers `Marie_1` (contre une éventuelle marque explicite de coréférence).