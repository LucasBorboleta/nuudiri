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
Va ← « a » / « o » / « u »
Ve ← « e » / « i »
Wa ← « aa » / « oo » / « uu »
We ← « ee » / « ii »
```

Les mots ont les structures suivantes :

```text
Mot ← M1 / M2 / M3 / M4
Mot ← M1 / M2 / M3 / M4
M1  ← (C V)                      &(C/ω)
M2  ← (C Vx Vy) (C Vy)           &(C/ω)  @(Vx Vy ← Va Ve / Ve Va)
M3  ← (C Wa) (C V) (C Va)        &(C/ω)
M4  ← (C We) (C V) (C V) (C Ve)  &(C/ω)
```

**Commentaires :**

* Dans l'expression `M2`, les deux occurrences de `Vy` désignent la même voyelle.
* Le symbole `ω` signifie « fin du flux ».
* L'expression `&(prédicat)` signifie satisfaire le `prédicat` *dans le flux* de caractères, mais *sans consommer* les caractères.
* L'expression `@(prédicat)` spécifie une assignation anticipée de variables à satisfaire. 
* Une paire `V V` n'est jamais prononcée comme une diphtongue. Ses deux voyelles sont prononcées séparément lorsqu'elles sont distinctes (exemple `iu`), et elles peuvent se prononcer comme une seule voyelle distinctement allongée lorsqu'elles sont répétées (exemple `aa`).

---

## 3. Dénombrement des combinaisons

## 3. Dénombrement des combinaisons

| $C$ | $V$ | $Vx\ Vy$ | $Wa$ | $We$ |
| :--- | :--- | :--- | :--- | :--- |
| 12 | 5 | 12 | 3 | 2 |
| | **$C\ V$** | **$C\ Vx\ Vy\ Vy$** | **$C\ Wa$** | **$C\ We$** |
| | 60 | 144 | 36 | 24 |
| | **$M1$** | **$M2$** | **$M3$** | **$M4$** |
| | 60 | 1 728 | 77 760 | 2 073 600 |
| | | **$M1 + M2$** | **$M1 + M2 + M3$** | **$M1 + M2 + M3 + M4$** |
| | | 1 788 | 79 548 | 2 153 148 |

Ratios par rapport à la combinatoire libre « $CV \dots CV$ » de même nombre de syllabes :

| $M1$ | $M2$ | $M3$ | $M4$ |
| :--- | :--- | :--- | :--- |
| 60 | 1 728 | 77 760 | 2 073 600 |
| **CV** | **CVCV** | **CVCVCV** | **CVCVCVCV** |
| 60 | 3 600 | 216 000 | 12 960 000 |
| **$M1$ / CV** | **$M2$ / CVCV** | **$M3$ / CVCVCV** | **$M4$ / CVCVCVCV** |
| 100 % | 48 % | 36 % | 16 % |


---

## 4. Random word generation

| $M1$ | $M2$ | $M3$ | $M4$ |
| :--- | :--- | :--- | :--- |
| se | seada | laakanu | siimidite |
| vi | leapa | loosusu | neeratiti |
| mu | paimi | maavisa | liikokete |
| da | siunu | daahesu | keerosoni |
| je | teumu | paakada | hiimenute |
| le | laete | taajuta | diivijine |
| me | reumu | maarulo | neenusopi |
| pe | taere | puupuma | hiiseleli |
| ji | niala | poovaku | niisahere |
| ku | meuhu | toomedo | jiisijose |
| hi | naene | poolora | hiijosari |
| di | tiuku | vuukoto | jiinehile |
| lu | roete | hooturu | heesomuni |
| vu | miaja | paakomo | miilukeve |
| jo | teada | roojusa | meerohaje |
| va | reata | paaluko | siivolehe |
| to | soele | luuluku | niijanome |
| ta | jiaha | naalaso | neemetuke |
| me | saere | naaviho | piisaruhe |
| mo | leuhu | vaarimu | peesasani |

## 5. Random sentence generation

Weights per word class: $M1 = 40$ ; $M2 = 50$ ; $M3 = 15$ ; $M4 = 5$.

1. deata.
2. pi liovo vaahupu vo pu.
3. le.
4. ro ki sa loonora he.
5. duukeno measa.
6. poopaju laeme leuku.
7. po hoolevu dueke je kuutavo soele te viava.
8. siata.
9. nioho ja toisi.
10. me.
11. ke tu ri su voepe.
12. loini.
13. maidi ruere.
14. jaipi haene.
15. vu.
16. su.
17. noipi pi poeve le nuete.
18. keetupivi hu taiki paeme na.
19. sairi.
20. diopo saete jaamato ja hiuvu teada doiti raete.
21. nueke.
22. jeuru seutu taeve diapa ni.
23. moodevo jiudu niala joiji vaapulu hu saepe veapa.
24. jo.
25. teopo ho na vaivi piada kuumapa tiikomali diana.
26. voene laehe kaamilu po doete.
27. ke liono.
28. toiti.
29. tiovo pa rueve ji seodo.
30. hueve vi.
31. heunu riisilipi moere so juene li piala riipumene.
32. poeme si do piala so.
33. tiono.
34. riaka duiti ruuniva deala ru hiolo nuene do.
35. nuimi reomo.
36. liaha diutu laili ra teojo noiri noeve moiji.
37. ma.
38. joiki roele.
39. ji.
40. siovo ma taede tueve doini neeputape duukisa je.
