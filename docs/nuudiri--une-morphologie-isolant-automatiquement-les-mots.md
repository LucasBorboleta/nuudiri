# Nuudiri : une morphologie isolant automatiquement les mots


## Sommaire

1. [Introduction](#1-introduction)
2. [Règles de grammaire pour former et analyser les mots](#2-règles-de-grammaire-pour-former-et-analyser-les-mots)
3. [Dénombrement des combinaisons](#3-dénombrement-des-combinaisons)
4. [Génération de mots aléatoires](#4-génération-de-mots-aléatoires)
5. [Génération de phrases aléatoires](#5-génération-de-phrases-aléatoires)

---

## 1. Introduction

Ce document contribue à la construction d'une langue fictive, le « Nuudiri », qui isole automatiquement les mots.

L'idée est d'adapter et de contraindre le schéma « $C_1 V_1 C_2 V_2 \dots C_n V_n$ », où « $C$ » et « $V$ » sont respectivement une consonne et une voyelle, de façon à déterminer automatiquement la fin de la séquence.

Le « Nuudiri » utilise les schémas « $C_1 V_1$ » et « $C_1 V_{1a} V_{1b} C_2 V_2 \dots C_n V_n$ ».

L'inventaire des consonnes et des voyelles est emprunté à un sous-ensemble du finnois, une langue à l'orthographe très régulière et connue pour sa distinction nette entre voyelles brèves et longues. Ce choix permet en outre, pour effectuer facilement des expériences auditives, de s'appuyer directement sur les moteurs modernes de synthèse vocale (*Text-to-Speech*) disponibles pour cette langue vivante.

> **Licence :** Nuudiri, une langue construite. Copyright (C) 2015-2026 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) — Licence Creative Commons BY-NC-SA. ![](../pictures/CC-BY-NC-SA.png)

---

## 2. Règles de grammaire pour former et analyser les mots

Les règles de formation, ou plutôt de reconnaissance, des mots sont exprimées dans un formalisme adapté des « grammaires analysantes » ou « PEG » en anglais (*Ford 2004 : Parsing Expression Grammars, A Recognition Based Syntactic Foundation*).

Les consonnes et les voyelles sont :
```text
C ← « d » / « h » / « j » / « k » / « l » / « m » / « n » / « p » / « r » / « s » / « t » / « v »
V ← « a » / « e » / « i » / « o » / « u »
```

Les sous-structures de voyelles utilisées dans les mots de 2, 3 et 4 syllabes sont :
```text
V2a ← « a » / « o » / « u »
V2e ← « e » / « i »
V3  ← « aa » / « oo » / « uu »
V4  ← « ee » / « ii »
```

Les mots ont les structures suivantes :

```text
Mot ← M1 / M2 / M3 / M4
M1  ← (C V)                     &(C/ω)
M2  ← (C Vx Vy) (C Vy)          &(C/ω)  @(Vx Vy ← V2a V2e / V2e V2a)
M3  ← (C V3) (C V) (C V)        &(C/ω)
M4  ← (C V4) (C V) (C V) (C V)  &(C/ω)
```

**Commentaires :**

* Dans l'expression `M2`, les deux occurrences de `Vy` désignent la même voyelle.
* Le symbole `ω` signifie « fin du flux ».
* L'expression `&(prédicat)` signifie satisfaire le `prédicat` *dans le flux* de caractères, mais *sans consommer* les caractères.
* L'expression `@(prédicat)` spécifie une assignation anticipée de variables à satisfaire. 
* Une paire `V V` n'est jamais prononcée comme une diphtongue. Ses deux voyelles sont prononcées séparément lorsqu'elles sont distinctes (exemple `iu`), et elles peuvent se prononcer comme une seule voyelle distinctement allongée lorsqu'elles sont répétées (exemple `aa`).

---

## 3. Dénombrement des combinaisons

| $C$ | $V$ | $Vx\ Vy$ | $V3$ | $V4$ |
| :--- | :--- | :--- | :--- | :--- |
| 12 | 5 | 12 | 3 | 2 |
| | **$C\ V$** | **$C\ Vx\ Vy\ Vy$** | **$C\ V3$** | **$C\ V4$** |
| | 60 | 144 | 36 | 24 |
| | **$M1$** | **$M2$** | **$M3$** | **$M4$** |
| | 60 | 1 728 | 129 600 | 5 184 000 |
| | | **$M1 + M2$** | **$M1 + M2 + M3$** | **$M1 + M2 + M3 + M4$** |
| | | 1 788 | 131 388 | 5 315 388 |

Ratios par rapport à la combinatoire libre « $CV \dots CV$ » de même nombre de syllabes :

| $M1$ | $M2$ | $M3$ | $M4$ |
| :--- | :--- | :--- | :--- |
| 60 | 1 728 | 129 600 | 5 184 000 |
| **CV** | **CVCV** | **CVCVCV** | **CVCVCVCV** |
| 60 | 3 600 | 216 000 | 12 960 000 |
| **$M1$ / CV** | **$M2$ / CVCV** | **$M3$ / CVCVCV** | **$M4$ / CVCVCVCV** |
| 100 % | 48 % | 60 % | 40 % |

---

## 4. Génération de mots aléatoires

| $M1$ | $M2$ | $M3$ | $M4$ |
| :--- | :--- | :--- | :--- |
| ro | hiudu | vuujoju | heevinoda |
| mo | hoeke | roojoje | peetotari |
| je | liumu | dootodu | peenopire |
| se | leuru | haapudu | viiriratu |
| le | laili | luureda | miikivosu |
| tu | kiupu | loohura | meepujoje |
| vu | soeve | luujeho | miilusera |
| ja | laeke | kuudomu | tiisomata |
| sa | diojo | haakoke | liilunasa |
| ti | taipi | paasido | neejimono |
| ve | veava | saaheho | meeruture |
| vo | heuju | juujivi | niinutodo |
| mu | heovo | luurahu | jeenajeno |
| te | keoko | noonuji | meesakuva |
| ka | moivi | ruurara | niininude |
| di | haeje | duutoto | tiidadeso |
| hu | nueme | huukinu | tiinutoru |
| je | riuju | laakuje | seemumala |
| ki | maete | ruulade | jiihiloji |
| ri | noete | juulipe | teeditodi |

---

## 5. Génération de phrases aléatoires

Avec les poids suivants par type de mot : $M1 = 40$ ; $M2 = 50$ ; $M3 = 15$ ; $M4 = 5$.

1. vuipi po na ji te pooreta si lu.
2. viusu loede.
3. jiudu sooharu kueje.
4. mu liupu mu rooresu sa pe paeke suunupa.
5. jaahajo ju loere ru vuidi ne heevejija ka.
6. tuusuko.
7. na.
8. me do koene huili seemideme.
9. no noisi taede nuene laamanu pa joorali reaha.
10. pa paele pu.
11. roehe jiojo peojo raele vo.
12. poehe.
13. peupu.
14. hi teunu jeaka he leala.
15. ho la deejajote si juujujo peoro ve liono.
16. ti noepe ra dairi kaahene.
17. me.
18. dioro je.
19. vaakido.
20. soeke nu keusu.
21. siumu deedosave do deaha peumu koeje ju po.
22. he.
23. noele muuviko.
24. muede ki.
25. ta na naamoju pe noivi li vu huiri.
26. suimi.
27. ma paivi jueje meunu vaavijo.
28. kaeke hi.
29. keaja.
30. riidijiho duese miaha.
31. kooviko no ko laaloli ja.
32. miudu.
33. koeke ru laivi reutu veumu saiki me puehe.
34. siuvu.
35. deerakino diupu heaka ja ti.
36. ro.
37. saeke veelumahe tuiki.
38. neunu.
39. me soivi deudu hioho do va hi leala.
40. heedovura mi ni di veava.