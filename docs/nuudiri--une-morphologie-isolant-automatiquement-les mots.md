# Nuudiri : une morphologie isolant automatiquement les mots

*(version 2026-1202-2106)*

---

## Sommaire

1. [Introduction](#1-introduction)
2. [Règles de grammaire pour former et analyser les mots](#2-règles-de-grammaire-pour-former-et-analyser-les-mots)
3. [Dénombrement des combinaisons](#3-dénombrement-des-combinaisons)
4. [Génération de mots aléatoires](#4-génération-de-mots-aléatoires)
5. [Génération de phrases aléatoires](#5-génération-de-phrases-aléatoires)

---

## 1. Introduction

Ce document construit une grammaire pour une langue fictive, le « Nuudiri », qui isole automatiquement les mots.

L'idée est de contraindre le schéma « $C_1 V_1 C_2 V_2 \dots C_n V_n$ », où « $C$ » et « $V$ » sont respectivement une consonne et une voyelle, de façon à déterminer automatiquement la fin de la séquence.

Le « Nuudiri » utilise les schémas « $C_1 V_1$ » et « $C_1 V_{1a} V_{1b} C_2 V_2 \dots C_n V_n$ ».

Un sous-ensemble du finnois a été utilisé par les consonnes et les voyelles, afin de profiter de la fonction « prononciation » de « Google Translate ».

> **Licence :** ![](./pictures/CC-BY-NC-SA.png)Nuudiri, une langue construite. Copyright (C) 2015-2026 [lucas.borboleta@free.fr](mailto:lucas.borboleta@free.fr) — Licence Creative Commons BY-NC-SA.

---

## 2. Règles de grammaire pour former et analyser les mots

Les règles de formation, ou plutôt de reconnaissance, des mots sont exprimées dans un formalisme adapté des « grammaires analysantes » ou « PEG » en anglais (*Ford 2004 : Parsing Expression Grammars, A Recognition Based Syntactic Foundation*).

Les consonnes et les voyelles sont :

* $C \leftarrow$ « d » / « h » / « j » / « k » / « l » / « m » / « n » / « p » / « r » / « s » / « t » / « v »
* $V \leftarrow$ « a » / « e » / « i » / « o » / « u »

Les sous-structures de voyelles utilisées dans les mots de 2, 3 et 4 syllabes sont :

* $V2a \leftarrow$ « a » / « o » / « u »
* $V2e \leftarrow$ « e » / « i »
* $V3 \leftarrow$ « aa » / « oo » / « uu »
* $V4 \leftarrow$ « ee » / « ii »

Les mots ont les structures suivantes :

* $\text{Mot} \leftarrow M1 / M2 / M3 / M4$
* $M1 \leftarrow (C\ V) \quad \&(C / \varepsilon)$
* $M2 \leftarrow (C\ Vx\ Vy)\ (C\ Vy) \quad \&(C / \varepsilon) \quad \&\&(Vx\ Vy \leftarrow V2a\ V2e / V2e\ V2a)$
* $M3 \leftarrow (C\ V3)\ (C\ V)\ (C\ V) \quad \&(C / \varepsilon)$
* $M4 \leftarrow (C\ V4)\ (C\ V)\ (C\ V)\ (C\ V) \quad \&(C / \varepsilon)$

**Commentaires :**

* Le symbole « $\varepsilon$ » signifie « une chaîne de caractères vide ».
* L'expression « $\&(\text{prédicat})$ » signifie satisfaire le « prédicat » dans le flux de caractères, mais sans consommer les caractères.
* L'expression « $\&\&(\text{prédicat})$ » est à satisfaire hors du flux de caractères.
* Une paire $V\ V$ n'est jamais prononcée comme une diphtongue. Ses deux voyelles sont prononcées séparément.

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

Le point en fin de chaque mot permet de générer une pause entre chaque mot dans « Google Translate ».

| $M1$ | $M2$ | $M3$ | $M4$ |
| :--- | :--- | :--- | :--- |
| ro. | hiudu. | vuujoju. | heevinoda. |
| mo. | hoeke. | roojoje. | peetotari. |
| je. | liumu. | dootodu. | peenopire. |
| se. | leuru. | haapudu. | viiriratu. |
| le. | laili. | luureda. | miikivosu. |
| tu. | kiupu. | loohura. | meepujoji. |
| vu. | soeve. | luujeho. | miilusero. |
| ja. | laeke. | kuudomu. | tiisomata. |
| sa. | diojo. | haakoke. | liilunasa. |
| ti. | taipi. | paasido. | neejimono. |
| ve. | veava. | saaheho. | meeruture. |
| vo. | heuju. | juujivi. | niinutodo. |
| mu. | heovo. | luurahu. | jeenajeno. |
| te. | keoko. | noonuji. | meesakuva. |
| ka. | moivi. | ruurara. | niininudi. |
| di. | haeje. | duutoto. | tiidadeso. |
| hu. | nueme. | huukinu. | diinutoru. |
| je. | riuju. | laakuje. | seemumalo. |
| ki. | maete. | ruulade. | jiihiloji. |
| ri. | noete. | juulipe. | teeditodi. |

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