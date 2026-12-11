# MECA0003-2 - Mécanique rationnelle

Synthèse du cours, une note par notion, construite à partir des synthèses des années précédentes rangées dans `synthèsesPdf/` (voir [[#Sources]]). Retour au [[Cours du Q1]].

L'examen comporte en général trois questions : une question de **théorie** (Q1), un exercice sur le **point matériel** (Q2 : force centrale, courbe de guidage mobile, masse variable) et un exercice sur le **solide** (Q3 : solide qui roule, moment d'inertie, pendule).

## Notations

Les vecteurs sont en gras : $\mathbf s$ position, $\dot{\mathbf s}$ vitesse, $\ddot{\mathbf s}$ accélération. $\frac{d}{dt}$ est la dérivée absolue, $\frac{\delta}{\delta t}$ la dérivée relative dans un repère mobile. $C$ est le centre d'inertie, $\mathbf c = \overrightarrow{OC}$. $\boldsymbol\omega$ est le vecteur de Poisson. $\mathbf J$ est le tenseur d'inertie. API : axes principaux d'inertie. RSG : roulement sans glissement. ddl : degré de liberté.

## Cinématique

- [[Référentiel et point matériel]]
- [[Trièdre de Frenet]]
- [[Coordonnées polaires et cylindriques]]
- [[Vecteur de Poisson]]
- [[Composition des vitesses et accélérations]] (entraînement, Coriolis, repère non inertiel)
- [[Grandeurs résultantes]] ($\mathbf Q$, $\mathbf N$, $\mathbf H$, $T$, $\mathbf G$, $\mathbf M$, $\mathcal P$)
- [[Cinématique du solide]]
- [[Roulement sans glissement]]
- [[Angles d'Euler]]

## Dynamique

- [[Lois de Newton]]
- [[Forces appliquées et forces de liaison]]
- [[Forces conservatives]]
- [[Loi de frottement]]
- Les théorèmes généraux : [[Théorème I - quantité de mouvement]], [[Théorème II - moment cinétique]], [[Théorème III - énergie cinétique]], et [[Théorème C]] pour passer au centre d'inertie
- [[Intégrales premières]]
- [[Diagramme de potentiel]]
- [[Équilibre et stabilité]]
- [[Bifurcation]]
- [[Analyse dimensionnelle et théorème Pi]]

## Mouvement du point matériel

- [[Chute libre et projectile]]
- [[Oscillateurs]] (amorti, frottement sec, couplés, résonance)
- [[Mouvement guidé]] (courbe ou surface, fixe ou mobile)
- [[Pendule simple et pendule tournant]]
- [[Force centrale]] (mouvement plan, Binet, coniques)
- [[Lois de Kepler et orbites]] (géostationnaire, échappement, Hohmann)
- [[Système à masse variable]]

## Mouvement du solide

- [[Centre d'inertie]] (symétries, superposition, Guldin)
- [[Tenseur d'inertie]] (API, transport, tenseurs usuels)
- [[Mouvement plan du solide]]
- [[Pendule plan et centre de percussion]]
- [[Boule de bowling]]
- [[Équations d'Euler]]
- [[Mouvement d'Euler-Poinsot]]
- [[Toupie]]
- [[Gyroscope et précession gyroscopique]]
- [[Équilibrage des systèmes tournants]]

## Méthodes et examen

- [[Méthodes de résolution]] : un algorithme de résolution par type d'exercice, tiré des examens 2023-2026 et des TP
- [[Méthode - point matériel]]
- [[Méthode - solide]]
- [[Questions de théorie]]

## Où relire

| La question demande… | Note |
| --- | --- |
| une définition ou une démonstration de cours | [[Questions de théorie]] |
| la trajectoire d'un satellite, d'une planète, une force en $1/r^2$ | [[Force centrale]], [[Lois de Kepler et orbites]] |
| un point sur une courbe ou une surface qui tourne | [[Mouvement guidé]], [[Composition des vitesses et accélérations]] |
| une fusée, une goutte, une chaîne | [[Système à masse variable]] |
| un solide qui roule, avec ou sans glissement | [[Mouvement plan du solide]], [[Roulement sans glissement]], [[Méthode - solide]] |
| un moment d'inertie à calculer | [[Tenseur d'inertie]], [[Centre d'inertie]] |
| un pendule | [[Pendule simple et pendule tournant]], [[Pendule plan et centre de percussion]] |
| des positions d'équilibre et leur stabilité | [[Équilibre et stabilité]], [[Diagramme de potentiel]], [[Bifurcation]] |
| une toupie, un gyroscope, un solide en rotation libre | [[Toupie]], [[Gyroscope et précession gyroscopique]], [[Mouvement d'Euler-Poinsot]] |

## Types d'exercices d'examen

Relevé de la synthèse de 2018, examens de 2011 à 2018.

| Session | Q1 | Q2 | Q3 |
| --- | --- | --- | --- |
| Janvier 2011 | solide qui roule | | |
| Août 2011 | proche des forces centrales | moment d'inertie + pendule | |
| Janvier 2012 | force centrale | pendule | |
| Août 2012 | solide qui roule | moment d'inertie + pendule | |
| Janvier 2013 | force centrale | moment d'inertie + pendule | |
| Août 2013 | courbe de guidage fixe | pendule | |
| Janvier 2014 | courbe de guidage mobile + pendule | théorie | |
| Août 2014 | théorie | force centrale | solide qui roule |
| Janvier 2015 | théorie | courbe de guidage mobile | solide qui roule |
| Août 2015 | théorie | courbe de guidage mobile | solide qui roule |
| Janvier 2016 | théorie | force centrale | moment d'inertie + point fixe |
| Août 2016 | théorie | masse variable | solide qui roule |
| Janvier 2017 | théorie | force centrale | solide qui roule (corrigé dans [[Méthode - solide]]) |
| Août 2017 | théorie | courbe de guidage mobile | solide qui roule + courbe de guidage fixe |
| Janvier 2018 | théorie | proche des forces centrales | solide qui roule + moment d'inertie |
| Août 2018 | théorie | force centrale | solide qui roule |

## Sources

| Fichier | Contenu | Pour |
| --- | --- | --- |
| [[2017 - Synthèse théorique - Maxime Meurisse.pdf]] | théorie complète, applications, aide aux exercices | la base de la plupart des notes |
| [[2017 - Méthode de résolution.pdf]] | méthode pas à pas, stabilité, oscillateurs, examen de janvier 2017 corrigé | [[Méthode - point matériel]], [[Méthode - solide]] |
| [[2018 - Synthèse.pdf]] | questions de théorie rédigées, exemples d'exercices, liste des examens | [[Questions de théorie]] |
| [[2021 - Synthèse.pdf]] | formulaire : pendules, force centrale, toupie, gyroscope, équilibrage | formules et discussions |
| [[2022 - Synthèse-1.pdf]] | méthodes d'exercice, formulaire d'inertie, tips | [[Mouvement plan du solide]], [[Tenseur d'inertie]] |
| [[2024 - Synthèse Anais Collignon-1.pdf]] | théorèmes généraux démontrés, Euler-Poinsot | [[Théorème C]], [[Mouvement d'Euler-Poinsot]] |
| [[2024 - Tips_Méca_Rat.pdf]] | questions de théorie courtes | [[Questions de théorie]] |

Les synthèses de 2017 renvoient aux pages du livre de référence du cours pour les études complètes (bowling, Euler-Poinsot, toupie, gyroscope).
