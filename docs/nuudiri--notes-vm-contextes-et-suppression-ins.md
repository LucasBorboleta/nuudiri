# Nuudiri : contextes, suppression d’`$ins` et ciblages `$pom $ctx` / `$poc $ctx`

> *Statut : Mémo autonome de spécification — acte le retrait définitif d’`$ins` de `P`, réutilise `$ctx` comme sélecteur de cible « one-shot » immédiatement après `$pom` ou `$poc` pour annoter le contexte actif (`active_ctx`), et précise les usages et anti-usages des blocs `$opn ... $cls` (en particulier leur exclusion du dialogue courant hors récit complexe). Complète `nuudiri--notes-vm-collections-x-et-cibles-oth-prv.md`.*

> **Licence :** Nuudiri, une langue construite. Copyright (C) 2015-2026 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) — Licence Creative Commons BY-NC-SA. ![](../pictures/CC-BY-NC-SA.png)

---

## 1. Décisions actées et typologie des boîtes

### 1.1. Suppression d’`$ins` et abandon de l’incise centrale

* **Enterrement de l’incise centrale (`A1 [B] A2`) :** tout enchâssement au milieu d’une proposition contredit le principe de linéarité plate du Nuudiri.
* **Retrait définitif d’`$ins` de `P` :** les anciens `$pre` / `$post` ont été redéployés en `$prm` / `$pom` (modifieurs nominaux) et `$prc` / `$poc` (connecteurs parallèles ciblant une prédication `A`). Conserver une particule `$ins` dédiée au contexte courant créerait une redondance inutile et peinerait à couvrir les annotations nominales brèves (lieu, temps, ton) sans verbe support.
* **Remplacement économe par `$pom $ctx` et `$poc $ctx` :** placer `$ctx` juste après `$pom` ou `$poc` redirige l’annotation vers `active_ctx` (`han` ou `ctx_k`), en couvrant aussi bien le registre nominal (`$pom $ctx`) que le registre propositionnel ou contextuel (`$poc $ctx`) — avec **une particule de moins** dans `P`.

### 1.2. Absence volontaire de `$prm $ctx` et `$prc $ctx`

Il n’existe **ni `$prm $ctx` ni `$prc $ctx`** : un contexte ne s’annote pas avant son ouverture (`$opn <clé>`). Cette asymétrie correspond à l’ergonomie orale : on ouvre d’abord le cadre, puis on le précise librement *en cours de route* (juste après `$opn`, entre deux phrases ou avant `$cls`), sans avoir à résumer le cadrage dans sa tête avant de parler.

### 1.3. Distinction nette des trois niveaux de « boîte »

Pour éviter de confondre sous le seul mot « contexte » des objets distincts, on sépare trois catégories :

| Objet | Constructeur | Portée et rôle |
| :--- | :--- | :--- |
| **Boîte prédicative isolée (`g_B`)** | `$prc` / `$poc` *(y compris `$poc $ctx`)* | Unique clause subordonnée (`B`) factuellement isolée de son parent |
| **Contexte multi-phrases (`ctx_k`)** *(et racine `han`)* | `$opn <clé> ... $cls <clé>` *(racine implicite : `han`)* | Conteneur de scène, récit, rêve, hypothèse ou bloc `$acc` réifié ; adressable via `$lst $ctx <clé>` |
| **Cadre énonciatif avec *role shift* (`ctx_cit`)** | `$opnmy ... $cls` | Discours rapporté ou pensée citée ; redéfinit `me` / `you` localement |

---

## 2. Règles formelles : `$pom $ctx` et `$poc $ctx`

> **Règle générale :** placer **`$ctx` immédiatement en position 1 après `$pom` ou `$poc`** redirige la cible de l’opérateur vers le contexte actif (`active_ctx`) au lieu de l’énoncé courant (`last_target` / `central_anchor`), sans modifier le reste de la syntaxe ni basculer dans un « mode contexte » persistant.

| Forme | Cible | Contenu admis après | Effet sur `last_target` / `central_anchor` |
| :--- | :--- | :--- | :--- |
| **`$pom <chaîne_nom>`** | `last_target` (`A` ou `B`) | Chaîne nominale (`L`, `$me`, `$you`, `$t`, `$l1`–`$l3`, `$wh`) — sans `$q`, `$oth`/`$prv`, `$lst $ctx` ni `$ctx` | Inchangés |
| **`$pom $ctx <chaîne_nom>`** | **`active_ctx`** | Idem *(répétition de `$ctx` interdite)* | **Inchangés** (ne déplace pas `last_target` vers `active_ctx`) |
| **`$poc L+ <cible>`** | `central_anchor` (`A`) | `L+` nu (1+ lexèmes de `L`) + prédication, `$z` ou `$lst $ctx <clé>` | `last_target ← B` *(ou `null` si `$lst $ctx`)* ; `central_anchor` inchangé |
| **`$poc $ctx L+ <cible>`** | **`active_ctx`** | Idem *(peut viser un autre bloc via `$lst $ctx <clé2>`)* | `last_target ← B` *(ou `null` si `$lst $ctx`)* ; `central_anchor` inchangé |

### 2.1. Déterminisme LL(1) et contraintes d’écriture

* **Zéro ambiguïté de lecture :** `$ctx` étant exclu des chaînes nominales de `$pom` et aucune particule n’étant admise avant `L+` dans `$poc`, un simple regard sur le premier jeton après `$pom` ou `$poc` suffit à la VM.
* **Unicité de position :** `$ctx` n’est valide **qu’en position 1** après `$pom` ou `$poc` (`$pom temps $ctx` et `$pom $ctx $ctx temps` sont rejetés). Il ne entre pas en collision avec `$lst $ctx <clé>` en position de cible (`$poc $ctx base $lst $ctx reve`).
* **Aucune rémanence implicite :** chaque annotation visant le contexte doit répéter `$ctx` (`$pom $ctx temps nuit $pom $ctx ton peur`). Ce coût d’un mot évite au locuteur comme à l’auditeur tout basculement d’état caché.
* **Hors périmètre de `($oth, $prv)` :** conformément à `nuudiri--collections-x-et-cibles-oth-prv.md`, `$oth` et `$prv` restent exclus de `$pom $ctx` comme de `$pom`. Les pointeurs explicites (`$me`, `$you`, `$t`, `$wh`, `$l1`–`$l3` en lecture) demeurent admis dans `<chaîne_nom>`.
* **Placement libre dans `active_ctx` :** `$pom $ctx` et `$poc $ctx` peuvent apparaître dès l’ouverture après `$opn <clé>` (même lorsque `central_anchor == null`), entre deux phrases ou en fin de bloc juste avant `$cls <clé>`.
* **Isolation factuelle de `B` dans `$poc $ctx` :** comme pour `$poc` ordinaire, la prédication `B` reste confinée dans sa boîte `g_B` reliée par `active_ctx --[L+]--> g_B`. Cela sépare proprement les décors, justifications ou méta-notes de la trame événementielle assertée dans `active_ctx`.
* **Portée dynamique d’`active_ctx` :**
  * Dans un bloc `$opn <clé> ... $cls <clé>`, `active_ctx` vaut `ctx_k`.
  * Dans un `$opnmy ... $cls`, `active_ctx` vaut `ctx_cit` (la citation), **jamais** le cadre parent.
  * À la racine (hors `$opn` et `$opnmy`), `active_ctx` vaut `han`.
  * Dès `$cls <clé>` refermé, `active_ctx` redevient le contexte parent ; pour juger ou relier le bloc clos, on emploie `$lst $ctx <clé>`.

---

## 3. Adaptations de la VM et auto-réparation (`$fix`)

### 3.1. Un delta minime sur la VM

La modification ne crée **aucun nouveau registre** ni **aucune pile supplémentaire** : `active_ctx` existe déjà dans `SavedFrame`. Les trois seuls changements sont :
1. retirer `$ins` de `P` et de la table de dispatch ;
2. tester `prochain jeton == $ctx` en entrée de `$pom` ;
3. ajouter un champ `target_node` à `OpenConn`.

```text
État par cadre (sauvegardé/restauré par SavedFrame lors d’$opn / $opnmy) :
  active_ctx     : NodeId                 // han à la racine, ou ctx_k actif
  pending_pre    : liste ordonnée de Mod | LinkPre
  central_anchor : NodeId | null
  last_target    : NodeId | null
  open_conn      : null | OpenConn{ kind ∈ {PRC, POC}, labels_L, saved_pending_pre, target_node }

À $pom :
  vérifier open_conn == null (sinon ERREUR)
  si prochain jeton == $ctx :
    consommer $ctx
    vérifier pending_pre est vide (sinon ERREUR : interdit entre $prm/$prc et A)
    lire <chaîne_nom> (sans $ctx, $q, $oth/$prv ni $lst $ctx)
    attacher Mod(<chaîne_nom>, @t_k) sur active_ctx
    // last_target et central_anchor restent inchangés
  sinon :
    vérifier last_target != null (sinon ERREUR)
    lire <chaîne_nom> ; attacher Mod(<chaîne_nom>, @t_k) sur last_target

À $poc :
  vérifier open_conn == null et pending_pre est vide (sinon ERREUR)
  si prochain jeton == $ctx :
    consommer $ctx
    target ← active_ctx                   // valide même si central_anchor == null
  sinon :
    vérifier central_anchor != null (sinon ERREUR)
    target ← central_anchor
  lire L+ (1 ou plusieurs lexèmes nus de L)
  open_conn ← OpenConn{ POC, L+, [], target }
  pending_pre ← []

Si open_conn != null et prochain jeton == $lst :
  exiger $lst $ctx <clé> et pending_pre vide (sinon ERREUR)
  node_B ← resolve_ctx(<clé>)
  clore open_conn :
    si PRC : ajouter LinkPre(labels_L, node_B, @t_k) à saved_pending_pre ; pending_pre ← saved_pending_pre
    si POC : émettre open_conn.target_node --[labels_L]--> node_B (@t_k)
  last_target ← null                      // interdit $pom juste après un contexte clos rappelé
  open_conn ← null

À la fermeture de X ($e / $ate, ou fin de $z <lexème>) :
  si open_conn != null :                  // X est B
    clore open_conn :
      si PRC : ajouter LinkPre(labels_L, X, @t_k) à saved_pending_pre ; pending_pre ← saved_pending_pre
      si POC : émettre open_conn.target_node --[labels_L]--> X (@t_k)
    last_target ← X                       // autorise $pom visant B ; central_anchor inchangé
    open_conn ← null
  sinon :                                 // X est A
    last_target ← X
```

### 3.2. Comportement de `$fix`

L’auto-réparation atomique s’applique sans règle spéciale supplémentaire :

| Situation | Effet de `$fix` |
| :--- | :--- |
| **`$pom $ctx temps nuit $fix`** | Marque toute l’unité `$pom $ctx temps nuit` en `slip` (pas de `$pom $ctx temps` orphelin) |
| **`$poc $ctx decor $fix`** *(avant `B`)* | Annule l’ouverture `open_conn` |
| **`$poc $ctx decor $v pleuvoir $fix`** *(pendant `B`)* | Annule l’unité la plus interne (`$v pleuvoir` → `slip`) ; `open_conn` (`$poc $ctx decor`) reste prêt pour la reprise (`$v neiger $e`) |
| **`$poc $ctx decor $v pleuvoir $e $fix`** *(après clôture de `B`)* | Retire tout le lien `$poc $ctx decor pleuvoir` (marqué `slip`) |

---

## 4. Usages légitimes

`$opn ... $cls` et le couple `$pom $ctx` / `$poc $ctx` relèvent avant tout du **registre narratif, argumentatif, analytique ou écrit** (et non du kit minimal de conversation quotidienne). Leurs usages pertinents sont :

1. **Récit, rêve, blague, fiction ou hypothèse multi-phrases :** isole épistémiquement plusieurs phrases dans `ctx_k` sans répéter `$prm hypothese` ou `$prm reve` à chaque énoncé, puis permet d’annoter l’ambiance globale (`$pom $ctx temps nuit`, `$pom $ctx ton peur`, `$poc $ctx decor $v pleuvoir $e $pom fort`) et de juger le bloc après `$cls <clé>` via `$lst $ctx <clé>`.
2. **Réification logique de blocs `$acc` :** lorsqu’une même proposition `A` reçoit plusieurs groupes disjonctifs ou conjonctifs distincts (ex. `(P xor N) et (V xor G) → R`), `$opn` + `$acc` + `$cls` crée des nœuds explicites rappelés ensuite par `$prc` / `$poc L+ $lst $ctx <clé>`.
3. **Exception légitime en dialogue — le récit ou scénario complexe :** en conversation courante, `$opn` ne sert pas — **sauf si l’un des locuteurs se lance dans un exposé, un récit, une anecdote ou une simulation hypothétique de plusieurs phrases** qui mérite d’être cadrée, isolée, annotée puis reprise en bloc (par exemple *« supposons le scénario suivant : … — est-ce que tu valides ? »*).
4. **Qualification globale d’une citation (`$opnmy`) :** à l’intérieur d’`$opnmy ... $cls`, `$pom $ctx` ou `$poc $ctx` qualifient l’ensemble du propos cité (`ctx_cit`), comme le ton ou l’attitude du personnage sur plusieurs phrases.
5. **Didascalies ou méta-notes de transcription (`han`) :** sur un script théâtral ou une transcription complète, `$pom $ctx` / `$poc $ctx` peuvent annoter la scène racine `han` sans créer de faux dialogue.
6. **Réflexion ou aparté de narrateur en récit :** permet de glisser une note hors-trame reliée au bloc narratif (`$poc $ctx note ...`), là où une simple phrase assertée se fondrait dans les événements racontés.

---

## 5. Anti-usages et pièges à éviter

* **Ne pas utiliser `$opn` dans un dialogue quotidien ordinaire** (type boulangerie `R1`–`R6`) : le contexte racine `han` et l’alternance des coroutines `C1`/`C2` suffisent déjà. Ouvrir et nommer une clé avant de parler impose une charge cognitive superflue hors récit complexe.
* **Ne pas utiliser `$pom $ctx` / `$poc $ctx` pour les digressions ou accidents conversationnels :**
  * **S’excuser / relancer une interaction sociale** → utiliser `$z pardon` (**2 mots**), jamais un « super-`$fix` » sur `han` (irréaliste à l’oral : on ne détricote pas une interaction sociale comme un lapsus syntaxique).