# MECA0003-2 - Mécanique rationnelle

Synthèse du cours, une note par notion, classée selon la table des matières du livre ([[MR_TM_New.pdf]]). Notations et démonstrations viennent des slides et des corrigés d'examen du Pr Delhez ; les synthèses des années précédentes complètent (voir [[#Sources]]). Retour au [[Cours du Q1]].

L'examen comporte en général trois questions : une question de **théorie** (Q1), un exercice sur le **point matériel** (Q2 : force centrale, courbe de guidage mobile, masse variable) et un exercice sur le **solide** (Q3 : solide qui roule, moment d'inertie, pendule).

## Notations

Ce sont celles des slides et des corrigés d'examen. Les vecteurs sont en gras, le produit vectoriel s'écrit $\wedge$.

| Symbole | Sens |
| --- | --- |
| $\mathbf s$, $\dot{\mathbf s}$, $\ddot{\mathbf s}$ | position, vitesse, accélération absolues |
| $\mathbf E_i$ ; $\mathbf e_i$ | axes inertiels ; axes mobiles |
| $\mathbf s = \mathbf b + \mathbf r$ | $\mathbf b$ : origine du repère mobile, $\mathbf r$ : position relative |
| $\mathbf s = \mathbf c + \boldsymbol\sigma$ | $\mathbf c = \overrightarrow{OC}$, $\boldsymbol\sigma$ : position depuis le centre d'inertie $C$ |
| $\dfrac{d}{dt}$ ; $\dfrac{\delta}{\delta t}$ | dérivée absolue ; dérivée relative, dans les axes mobiles |
| $\boldsymbol\omega$ | vecteur de Poisson, vitesse de rotation |
| $\mathbf v_a, \mathbf v_e, \mathbf v_r$ ; $\mathbf a_c$ | absolue, d'entraînement, relative ; Coriolis |
| $\boldsymbol\tau, \boldsymbol\nu, \boldsymbol\beta$ ; $\lambda$ | trièdre de Frenet ; abscisse curviligne |
| $\mathbf Q_O, \mathbf N_O, \mathbf H_O, T_O$ | moment statique, quantité de mouvement, moment cinétique, énergie cinétique |
| $\mathbf G, \mathbf M_O, \mathcal P_O$ | force résultante, moment résultant, puissance |
| $\mathcal V$ ; $E$ | énergie potentielle ; énergie mécanique $T_O + \mathcal V$ |
| $\mathbf J_O$ ; $J_{xy} = +\int xy\,dm$ | tenseur d'inertie ; produit d'inertie (signe moins dans la matrice) |
| $\mathbf v_{21}, \mathbf G_{12}$ | glissement de II par rapport à I ; force de I sur II |
| $\mathbf R = N\,\mathbf e_y + T\,\mathbf e_x$ | réaction : composantes normale et tangentielle |
| $\mu_s$ ; $\mu$ | frottement statique ; dynamique |
| $h$ ; $e$ | moment cinétique et énergie **par unité de masse** (force centrale) |
| $r_*$, $t^\star$ | valeur particulière (équilibre, changement de régime) |

$T$ sans indice désigne la période ou une réaction tangentielle, selon le contexte. API : axes principaux d'inertie. RSG : roulement sans glissement (« r.s.gl. » dans les slides). ddl : degré de liberté.

> [!info] Syllabus et slides
> Le [[Syllabus_Mecanique_rationnelle-1.pdf|syllabus]] utilise parfois d'autres symboles : $\times$ au lieu de $\wedge$, $\mathbf v_C$ au lieu de $\dot{\mathbf c}$, $\otimes$ pour les dyades. À l'examen, suivre les slides.

## [[Chapitre 1 - Dynamique du point matériel]]

- [[Référentiel et point matériel]] (repère inertiel, hypothèse du point matériel, ddl)
- [[Lois de Newton]] (les trois lois et leurs conditions de validité)
- [[Forces appliquées et forces de liaison]] (forces données et réactions inconnues)
- [[Loi de frottement]] (modèle de Coulomb, $\mu$, $\mu_s$, $\mu_\Omega$)
- [[Chute libre et projectile]] (sans et avec résistance de l'air)
- [[Mouvement dans un champ électromagnétique]] (hélice, dérive, résonance)
- [[Oscillateurs]] (libre, amorti, forcé, frottement sec, couplés)
- [[Trièdre de Frenet]] ($\boldsymbol\tau$, $\boldsymbol\nu$, $\boldsymbol\beta$, accélérations tangentielle et normale)
- [[Vecteur de Poisson]] (dérivée dans des axes mobiles)
- [[Composition des vitesses et accélérations]] (entraînement, relative, Coriolis)
- [[Coordonnées polaires et cylindriques]] (cylindriques et sphériques)
- [[Repère inertiel et forces fictives d'inertie]] (centrifuge, Coriolis, Terre, pendule de Foucault)

## [[Chapitre 2 - Système de points matériels]]

- [[Grandeurs résultantes]] ($\mathbf Q_O$, $\mathbf N_O$, $\mathbf H_O$, $T_O$, $\mathbf G$, $\mathbf M_O$, $\mathcal P_O$)
- [[Théorème I - quantité de mouvement]] ($\dot{\mathbf N}_O = \mathbf G^{ext}$)
- [[Théorème II - moment cinétique]] ($\dot{\mathbf H}_O = \mathbf M_O^{ext}$)
- [[Théorème III - énergie cinétique]] ($\dot T_O = \mathcal P_O$, intérieures comprises)
- [[Forces conservatives]] ($\mathbf F = -\nabla\mathcal V$)
- [[Système à masse variable]] (fusée, goutte, chaîne)
- [[Statique et expressions intégrales des théorèmes]] (équilibre, impulsion, chocs)

## [[Chapitre 3 - Analyse du mouvement du point matériel]]

- [[Analyse dimensionnelle et théorème Pi]] (variables sans dimension, niveaux de résolution)
- [[Intégrales premières]] (énergie, moment cinétique)
- [[Diagramme de potentiel]] (zones accessibles, points de réflexion)
- [[Pendule simple et pendule tournant]] (courbe fixe et courbe mobile types)
- [[Plan de phase]] ($(q, \dot q)$, centre, selle, séparatrice)
- [[Équilibre et stabilité]] (recherche des équilibres, linéarisation)
- [[Bifurcation]] (changement du nombre d'équilibres)
- [[Mouvement guidé]] (courbe ou surface, fixe ou mobile)
- [[Force centrale]] (mouvement plan, Binet, coniques, deux corps)
- [[Lois de Kepler et orbites]] (satellites, échappement, Hohmann)
- [[Mouvement dans un champ électromagnétique non uniforme]] (dipôle, point miroir, aurores)

## [[Chapitre 4 - Dynamique du solide indéformable]]

- [[Cinématique du solide]] (milieu continu, $\dot{\mathbf s} = \dot{\mathbf c} + \boldsymbol\omega\wedge\boldsymbol\sigma$)
- [[Centre d'inertie]] (symétries, superposition, Guldin)
- [[Théorème C]] (passage de $O$ à $C$)
- [[Tenseur d'inertie]] (API, transport, tenseurs usuels)
- [[Théorèmes généraux du solide]] (6 équations indépendantes, point fixe, cohésion)
- [[Contact entre deux solides et liaisons]] ($\mathbf v_{21}$, $\mathbf G_{12}$, puissance, pivot, glissière, rotule)

## [[Chapitre 5 - Solides en mouvement plan]]

- [[Mouvement plan du solide]] (3 ddl, conditions, choix des équations)
- [[Pendule plan et centre de percussion]] (pendule composé, pendule simple équivalent)
- [[Roulement sans glissement]] (plan incliné, course, grande boucle)
- [[Systèmes de plusieurs solides et hiérarchie de modèles]] (choix du système, prisme mobile, suspension)

## [[Chapitre 6 - Mouvement des solides dans l'espace]]

- [[Boule de bowling]] (glissement puis roulement, effet)
- [[Équations d'Euler]] (théorème II$_C$ dans les API)
- [[Mouvement d'Euler-Poinsot]] (solide libre, cônes, stabilité)
- [[Angles d'Euler]] ($\varphi$, $\theta$, $\psi$)
- [[Toupie]] (trois intégrales premières, $f(u)\le 0$)
- [[Gyroscope et précession gyroscopique]] (rigidité, précession, couple de réaction)
- [[Équilibrage des systèmes tournants]] (statique et dynamique)

## Méthodes et examen

- [[Méthodes de résolution]] : un algorithme de résolution par type d'exercice, tiré des examens 2023-2026 et des TP
- [[Méthode - point matériel]]
- [[Méthode - solide]]
- [[Questions de théorie]]
- [[Exercice type examen - Centre et tenseur d'inertie]]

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
| une charge dans un champ $\mathbf E$ ou $\mathbf B$ | [[Mouvement dans un champ électromagnétique]] |
| un repère en rotation, la Terre, Foucault | [[Repère inertiel et forces fictives d'inertie]] |
| plusieurs solides en contact | [[Contact entre deux solides et liaisons]], [[Systèmes de plusieurs solides et hiérarchie de modèles]] |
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
| [[MR_TM_New.pdf]] | table des matières du livre 2025 | le classement par chapitre |
| [[Lesson_1.pdf]] | dérivation dans des axes mobiles | chapitre 1 |
| [[Slides_7_2020.pdf]] | théorème C, théorèmes généraux, contact, liaisons | chapitre 4 |
| [[Slides_8_2020.pdf]] | mouvements plans, pendule, percussion | chapitre 5 |
| [[Slides_9_2020.pdf]] | bowling, Euler-Poinsot, stabilité | chapitre 6 |
| [[Slides_X_2020.pdf]] | toupie | [[Toupie]] |
| [[Slides_XI_2020.pdf]] | gyroscope, équilibrage | [[Gyroscope et précession gyroscopique]] |
| [[Syllabus_Mecanique_rationnelle-1.pdf]] | cours et TP rédigés, avec renvois au livre | tous les chapitres |
| [[MecaNov26_pub.pdf]] | interrogation de novembre 2026 corrigée | [[Système à masse variable]], [[Force centrale]] |
| [[2017 - Synthèse théorique - Maxime Meurisse.pdf]] | théorie complète, applications, aide aux exercices | la base de la plupart des notes |
| [[2017 - Méthode de résolution.pdf]] | méthode pas à pas, stabilité, oscillateurs, examen de janvier 2017 corrigé | [[Méthode - point matériel]], [[Méthode - solide]] |
| [[2018 - Synthèse.pdf]] | questions de théorie rédigées, exemples d'exercices, liste des examens | [[Questions de théorie]] |
| [[2021 - Synthèse.pdf]] | formulaire : pendules, force centrale, toupie, gyroscope, équilibrage | formules et discussions |
| [[2022 - Synthèse-1.pdf]] | méthodes d'exercice, formulaire d'inertie, tips | [[Mouvement plan du solide]], [[Tenseur d'inertie]] |
| [[2024 - Synthèse Anais Collignon-1.pdf]] | théorèmes généraux démontrés, Euler-Poinsot | [[Théorème C]], [[Mouvement d'Euler-Poinsot]] |
| [[2024 - Tips_Méca_Rat.pdf]] | questions de théorie courtes | [[Questions de théorie]] |

Les numéros de page du livre cités dans les notes sont ceux de l'édition 2025. Les synthèses de 2017 renvoient à une édition plus ancienne : leurs numéros de page ne correspondent plus.
