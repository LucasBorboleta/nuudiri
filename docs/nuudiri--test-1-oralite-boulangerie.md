# Nuudiri : mémo du test d'oralité (dialogue de la boulangerie)

> *Statut : Note de travail / banc d'essai sur le socle à 52 particules (48 primitives + 4 contractions)*

## 1. Objectif du test
Éprouver la **parlabilité** du Nuudiri en situation réelle (échange de comptoir, hésitation/lapsus, citation rapportée), en distinguant nettement :
* les **contrats stricts de la Machine Virtuelle (VM)** ($E_{\text{gram}}$, aveugle au lexique sur $W = P \sqcup L$),
* les **conventions d'usage et idiomes de surface** ($E_{\text{sem}}$, $E_{\text{corp}}$ et dictionnaire).

---

## 2. Script de référence (français)
1. **Client :** « Bonjour ! Je voudrais deux baguettes, s'il vous plaît. »
2. **Boulangère :** « Bonjour. Pardon, vous avez dit deux ou trois ? »
3. **Client :** « Deux — enfin, non, une baguette et un gâteau. »
4. **Boulangère :** « Très bien. Paul m'a dit ce matin : "Je passerai prendre le gâteau." »
5. **Client :** « Ah, c'est pour lui ! Alors je prends seulement la baguette. »
6. **Boulangère :** « Parfait, merci beaucoup. »

---

## 3. Retours de relecture par réplique

### Réplique 1 — Salutation et commande
* **Traduction d'essai initiale :**
  `$abo $you boulangère $z bonjour $svo $me $a vouloir $a baguette deux $e $z merci`
* **Observations :**
  * **Vocatif :** `$abo $you madame` est plus naturel et poli que `$abo $you boulangère`. En contexte moins formel, un simple `$z bonjour` suffit (destinataire résolu par $E_{\text{corp}}$).
  * **Tournure idiomatique envisagée :** `$abo baguette deux $z vouloir $z merci`.
  * *Point de vigilance VM :* d'après la règle `2.3.5` (non-dépliement de `$z`, pas de pioche argumentale cachée), `$z vouloir` ne récupère pas automatiquement `baguette deux` comme objet. À documenter soit comme **routine lexicale de comptoir**, soit à garder en prédication courte (`$svo $me $a vouloir $a baguette deux $e`).

### Réplique 2 — Demande de confirmation
* **Traduction d'essai initiale :**
  `$z bonjour $z pardon $pre question $svo $you $a dire $a $agg xor $a deux $a trois $e $e`
* **Formule idiomatique retenue :**
  `$abo $agg xor $a deux $a trois $e $z choisir $z pardon`
* **Observations :**
  * `$z choisir` est plus juste que `$z repeter` (il s'agit de trancher entre deux quantités, pas de réentendre la phrase).
  * *Corrections syntaxiques appliquées :* `$abo` (et non `$about`), présence obligatoire de `$a` avant `trois`, clôture simple `$e` après `$agg` (pas de `$ee` puisque `$z` est auto-clos).

### Réplique 3 — Hésitation et autocorrection
* **Proposition :**
  ```text
  $ans baguette deux $e
  $fix $z pardon
  $ans baguette un $set gâteau $e
  ```
* **Observations :**
  * L'usage d'un agrégat plat (`baguette un $set gâteau`) dans `$ans` exprime proprement la commande globale.
  * **Nouvelle piste de VM — `$fix` (53e particule potentielle) :** permet d'éviter l'empilement lourd de `$ans` + `$pre non` pour réparer un lapsus. Maintenir `$z pardon` (et non `$pardon`, car `pardon` $\in L$).

### Réplique 4 — Citation rapportée (`$opnmy`)
* **Traduction d'essai initiale :**
  `$sv bien $a $ctx $e $opnmy parole Paul $l1 $a $me $sv $me $a passer $e $post temps $a matin $e $cls parole $svoi $l1 $a dire $a $lst $ctx parole $a $me $e`
* **Points de friction et éclairage LSF :**
  * La traduction d'essai cumulait `$opnmy ... $cls` et une reprise explicite `$svoi $l1 $a dire ... $lst $ctx parole`, rendant la phrase lourde à l'oral.
  * En **LSF** (langue des signes française), on pose d'abord le repère (*locus*) de Paul et le cadre temporel (*matin*), puis le *role shift* (bascule corporelle) **porte à lui seul** la citation, souvent sans verbe *dire* obligatoire.
  * *Pistes d'allègement en Nuudiri :* ancrer le cadre temporel en amont, éviter de répéter `dire` lorsque `$opnmy` suffit à attribuer la parole à l'oral, et regrouper *passer prendre* (via `$seq` ou un circonstant `$post`).

### Répliques 5 et 6 — Conclusion de l'échange
* **Réplique 5 :** `$z ah $pre cause $a $l1 $e $svo $me $a prendre $a baguette seul $e`
  * `$l1` reste valide après `$cls parole` (pointe toujours sur Paul).
  * À préciser plus tard dans le lexique : nuance entre `baguette seul` et l'exclusivité *« rien d'autre »*.
* **Réplique 6 :** `$z parfait $z merci $post beaucoup`
  * Enchaînement fluide de deux actes `$z` auto-clos.

---

## 4. Piste ouverte : mécanique de `$fix` (53e particule ?)
Si `$fix` est intégré à l'inventaire fermé $P$ (49 primitives + 4 contractions = **53 particules**), trois décisions resteront à trancher :
1. **Portée :** révocation de la seule dernière boîte émise (ex. `ans1`) ou d'un bloc jusqu'à une frontière (`$e`, `$cls`, début de tour) ?
2. **Effets de bord et horodatage :** privilégier un mode *append-only* (statut/arc d'annulation préservant l'historique horodaté) ou un *rollback* local (délicat si `$abo` ou une écriture de locus a eu lieu) ?
3. **Syntaxe :** `$fix` strictement auto-clos (sans argument ni `$e`, pour ne pas capturer `$z pardon` qui le suit).

---

## 5. Bilan d'étape sur la « parlabilité »
* **Position typologique :** plus discipliné et explicite que le Toki Pona, nettement moins lourd que le Lojban grâce au plafond de valence à 3 actants, aux contractions (`$at`, `$ata`, `$ate`, `$ee`) et aux 3 loci référentiels.
* **Prochaines étapes possibles (après repos) :**
  * Définir formellement `$fix` ou le classer comme convention de réparation orale.
  * Esquisser un mini-lexique d'usage pour tester la lecture à voix haute et la distinction acoustique des particules.
  * Tester la réplique 4 en version allégée (sans le verbe `dire` final).