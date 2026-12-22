# Référentiel et point matériel

> **Chapitre 1** · Livre § 1.1, p. 5 · Slides [[Lesson_1.pdf#page=2|Lesson 1, p. 2-4]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=5|syllabus p. 5]] · [[Chapitre 1 - Dynamique du point matériel|retour au chapitre]]

La **cinématique** étudie le mouvement sans s'occuper de ses causes. La **dynamique** relie ce mouvement aux forces qui le provoquent (voir [[Lois de Newton]]).

## Référentiel

Pour décrire un mouvement, on choisit un **système de référence** : une origine $O$ et une base orthonormée directe $\mathbf E_1, \mathbf E_2, \mathbf E_3$. Toute vitesse et toute accélération sont relatives à ce référentiel. Changer de référentiel change les vitesses : c'est l'objet de [[Composition des vitesses et accélérations]].

## Point matériel

Le modèle le plus simple d'un objet est le **point matériel** : un point sans volume, doté d'une masse constante $m$.

Sa position est le vecteur $\mathbf s = \overrightarrow{OP}$. On l'écrit en fonction de **coordonnées généralisées** $q_1, q_2, q_3$ :

$$\mathbf s = \mathbf s(q_1, q_2, q_3, t)$$

La relation $\mathbf s = \mathbf s(t)$ est la **loi du mouvement**.

## Vitesse et accélération

$$\dot{\mathbf s} = \frac{d\mathbf s}{dt} = \lim_{\Delta t\to 0}\frac{\mathbf s(t+\Delta t)-\mathbf s(t)}{\Delta t}, \qquad \ddot{\mathbf s} = \frac{d\dot{\mathbf s}}{dt}$$

Ces dérivées dépendent de la base dans laquelle on dérive, c'est-à-dire des vecteurs que l'on considère comme fixes. Le [[Vecteur de Poisson]] dit comment passer d'une base à l'autre.

## Bases utiles

- La base liée à la trajectoire : [[Trièdre de Frenet]].
- Les bases polaires et cylindriques : [[Coordonnées polaires et cylindriques]], les plus utilisées en exercice.

## Degrés de liberté

Le nombre de **degrés de liberté** (ddl) est le nombre de coordonnées généralisées indépendantes. Un point libre en a 3. Chaque liaison en retire un et fait apparaître une force de liaison (voir [[Forces appliquées et forces de liaison]]). Un solide en a au plus 6 (voir [[Cinématique du solide]]).
