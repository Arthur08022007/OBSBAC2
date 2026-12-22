# Équations d'Euler

> **Chapitre 6** · Livre § 6.2, p. 282 · Slides [[Slides_9_2020.pdf#page=9|9 (2020), p. 9 et 12-13]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=192|syllabus p. 192]] · [[Chapitre 6 - Mouvement des solides dans l'espace|retour au chapitre]]

## Énoncé

Les équations d'Euler sont les équations scalaires obtenues en projetant sur les **axes principaux d'inertie** d'un solide le [[Théorème II - moment cinétique|théorème du moment cinétique]] rapporté à des axes centrés au centre d'inertie (ou en un point fixe du solide) et constamment parallèles à des axes inertiaux :

$$\begin{cases}J_1\dot\omega_1 + (J_3 - J_2)\,\omega_2\omega_3 = M_1\\ J_2\dot\omega_2 + (J_1 - J_3)\,\omega_1\omega_3 = M_2\\ J_3\dot\omega_3 + (J_2 - J_1)\,\omega_1\omega_2 = M_3\end{cases}$$

$(\omega_1, \omega_2, \omega_3)$ et $(M_1, M_2, M_3)$ sont les composantes, dans les API, du vecteur de Poisson et du moment des forces appliquées ; $J_1, J_2, J_3$ sont les moments principaux d'inertie (voir [[Tenseur d'inertie]]).

Moyen mnémotechnique : permutation circulaire $1\to 2\to 3\to 1$. Dans la $i$-ème équation, le coefficient est $(J_k - J_j)$ où $(i, j, k)$ est dans l'ordre circulaire.

## Démonstration

Dans les API liés au solide, $\mathbf J_C$ est constant et $\mathbf H_C = J_1\omega_1\mathbf e_1 + J_2\omega_2\mathbf e_2 + J_3\omega_3\mathbf e_3$. Avec la formule du [[Vecteur de Poisson]] (le repère des API tourne avec $\boldsymbol\omega$) :

$$\dot{\mathbf H}_C = \frac{\delta\mathbf H_C}{\delta t} + \boldsymbol\omega\wedge\mathbf H_C = \mathbf M_C$$

La composante selon $\mathbf e_1$ de $\boldsymbol\omega\wedge\mathbf H_C$ est $\omega_2J_3\omega_3 - \omega_3J_2\omega_2 = (J_3 - J_2)\omega_2\omega_3$. Idem pour les deux autres.

## Où on les utilise

- [[Mouvement d'Euler-Poinsot]] : $\mathbf M_C = \mathbf 0$, étude de la stabilité de la rotation autour d'un axe principal.
- Question de théorie classique : énoncer les équations et dire ce que sont chacun des termes (voir [[Questions de théorie]]).

## Cas particuliers

- **Solide de révolution** ($J_1 = J_2$) sans moment extérieur : $\dot\omega_3 = 0$, le spin $\omega_3 = n$ est constant, et $\omega_1\dot\omega_1 + \omega_2\dot\omega_2 = 0$, donc $\Vert\boldsymbol\omega\Vert$ aussi. C'est la question posée en janvier 2025.
- **Rotation autour d'un seul axe principal** : les produits disparaissent, on retrouve $J\dot\omega = M$ du mouvement plan.
