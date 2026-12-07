# Cinématique du solide

Un **solide** (indéformable) garde constantes les distances entre deux quelconques de ses points.

## Degrés de liberté

Le mouvement le plus général d'un solide dans l'espace est fixé par **6 scalaires** : 3 de translation et 3 de rotation. On les décrit par la vitesse d'un point de référence $B$ du solide et par le [[Vecteur de Poisson]] $\boldsymbol\omega$ d'un repère lié au solide.

## Champ des vitesses

Avec $\mathbf b = \overrightarrow{OB}$ et $\mathbf r = \overrightarrow{BP}$ pour un point $P$ du solide :

$$\mathbf s = \mathbf b + \mathbf r, \qquad \dot{\mathbf s} = \dot{\mathbf b} + \boldsymbol\omega\wedge\mathbf r$$

C'est la [[Composition des vitesses et accélérations]] avec une vitesse relative nulle. Le champ est la superposition d'une translation commune $\dot{\mathbf b}$ et d'une rotation $\boldsymbol\omega$.

Choix du point de référence :

- le solide a un **point fixe** : on le prend comme origine, et $\dot{\mathbf s} = \boldsymbol\omega\wedge\mathbf s$ ;
- sinon, on prend le **centre d'inertie** $C$ : $\dot{\mathbf s} = \dot{\mathbf c} + \boldsymbol\omega\wedge\mathbf r$. C'est ce qui permet d'utiliser le [[Théorème C]].

## Mouvement plan

Un solide est en **mouvement plan** quand trois de ses points non alignés restent dans des plans parallèles fixes, de normale $\mathbf k$. Alors $\dot{\mathbf c}\perp\mathbf k$ (2 ddl de translation) et $\boldsymbol\omega = \omega\,\mathbf k$ (1 ddl de rotation) : **3 ddl au plus**. Voir [[Mouvement plan du solide]].

## Liaisons usuelles

Chaque liaison retire des ddl :

- point fixe : bloque la translation de ce point (2 liaisons en mouvement plan) ;
- contact avec un plan : la vitesse normale du point de contact est nulle ;
- [[Roulement sans glissement]] : la vitesse de glissement est nulle.

Le nombre de ddl restant est le nombre de coordonnées généralisées à introduire. C'est l'étape 2 de la [[Méthode - solide]].

## Orientation

Dans l'espace, l'orientation du solide se repère avec les [[Angles d'Euler]].
