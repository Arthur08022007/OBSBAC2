# Diagramme de potentiel

> **Chapitre 3** · Livre § 3.4, p. 86 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=62|syllabus p. 62]] · [[Chapitre 3 - Analyse du mouvement du point matériel|retour au chapitre]]

## Principe

L'[[Intégrales premières|intégrale première]] de l'énergie $T_O + \mathcal V(q) = E$ a une structure utile : $T_O\ge 0$, donc

$$T_O = E - \mathcal V(q)\ge 0 \quad\Rightarrow\quad \text{seules les positions où } \mathcal V(q)\le E \text{ sont accessibles.}$$

Plus généralement, on obtient souvent une intégrale première de la forme

$$f(q)\,\dot q^2 + g(q) = C, \qquad f(q) > 0$$

Le premier terme joue le rôle de l'énergie cinétique, $g(q)$ celui d'un potentiel (« potentiel effectif »). Le graphe de $g$ est le **diagramme de potentiel**.

## Lecture du diagramme

On trace $g(q)$ et la droite horizontale $C$.

| Zone ou point | Signification |
| --- | --- |
| $C\ge g(q)$ | **puits de potentiel** : région accessible |
| $C < g(q)$ | **barrière de potentiel** : infranchissable |
| zéro simple de $C - g(q)$ | **point de réflexion** : la vitesse s'annule et change de signe |
| zéro multiple de $C - g(q)$ | **point d'équilibre** |

Un minimum de $g$ est un équilibre stable, un maximum un équilibre instable (voir [[Équilibre et stabilité]]).

## Types de mouvement dans un puits

- **Oscillatoire** (périodique) : entre deux points de réflexion.
- **Asymptotique** borné : le système tend vers un maximum de $g$ (équilibre instable) sans jamais l'atteindre.
- **Apériodique non borné** : le puits s'étend à l'infini.

Plus on approche d'une barrière, plus $T_O$ diminue.

## Période

Pour un mouvement périodique entre $s_1$ et $s_2$ avec $\frac12 m\dot s^2 + \mathcal V(s) = E$ :

$$T = 2\int_{s_1}^{s_2}\sqrt{\frac{m}{2\,(E - \mathcal V(s))}}\;ds$$

## Exemples

- [[Pendule simple et pendule tournant]] : discussion selon $e = E/(mga)$.
- [[Force centrale]] : potentiel effectif $\mathcal V(r) = \dfrac{h^2}{2r^2} - \dfrac{\mu}{r}$, qui donne cercle, ellipse ou trajectoire ouverte.
- [[Toupie]] : la fonction $f(u)$ avec $u = \cos\theta$.

Le diagramme est une question de théorie et un point de discussion attendu à l'examen : ne jamais oublier de placer $C$ par rapport aux extrema de $g$.
