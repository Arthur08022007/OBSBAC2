# Oscillateurs

> **Chapitre 1** · Livre § 1.6 et 1.7, p. 22 et 32 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=8|syllabus p. 8]] · [[Chapitre 1 - Dynamique du point matériel|retour au chapitre]]

Pour un système masse-ressort horizontal, placer l'origine à la **longueur naturelle** du ressort. S'il est vertical, la placer à la **position d'équilibre statique** : le poids disparaît alors de l'équation.

## Oscillateur amorti

Masse $m$, ressort $k$, amortisseur visqueux $c$ :

$$m\ddot x = -c\dot x - kx \quad\Leftrightarrow\quad \ddot x + 2\zeta\omega_0\dot x + \omega_0^2 x = 0$$

$$\omega_0 = \sqrt{\frac km}\ \text{(pulsation propre)}, \qquad \zeta = \frac{c}{2\sqrt{km}}\ \text{(facteur d'amortissement)}, \qquad T_0 = \frac{2\pi}{\omega_0}$$

| Régime | Condition | Comportement |
| --- | --- | --- |
| Sous-critique | $\zeta < 1$ | oscillations de pulsation $\omega_0\sqrt{1-\zeta^2}$, amplitude qui décroît comme $e^{-\zeta\omega_0 t}$ |
| Critique | $\zeta = 1$ | retour le plus rapide, sans oscillation |
| Surcritique | $\zeta > 1$ | pas d'oscillation, retour plus lent |

Les régimes critique et surcritique peuvent franchir **une fois** l'équilibre, selon les conditions initiales. L'énergie décroît : $\dot E = -c\dot x^2$.

## Réponse à une excitation harmonique

$m\ddot x + c\dot x + kx = F_0\cos\omega t$ : la solution est la somme d'un **transitoire** (solution homogène, qui s'amortit) et d'une réponse **stationnaire** $x_p = X\cos(\omega t - \phi)$, avec $r = \omega/\omega_0$ :

$$X = \frac{F_0/k}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad \cos\phi = \frac{1 - r^2}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad \sin\phi = \frac{2\zeta r}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}$$

- Si $\zeta < 1/\sqrt2$, l'amplitude est maximale en $\omega_r = \omega_0\sqrt{1 - 2\zeta^2}$ : c'est la **résonance**. Sinon, il n'y a pas de pic.
- Sans amortissement et avec $\omega = \omega_0$, la solution particulière est $\dfrac{F_0}{2m\omega_0}\,t\sin\omega_0t$ : l'amplitude croît linéairement.

## Oscillateur avec frottement sec

Masse sur un sol avec frottement de Coulomb (voir [[Loi de frottement]]) :

$$\ddot x + \omega_0^2 x = \begin{cases}-\mu g & \text{si } \dot x > 0\\ +\mu g & \text{si } \dot x < 0\end{cases}$$

Le mouvement se fait par **phases**, une par signe de $\dot x$. Démarche :

1. Fixer le signe de $\dot x$ pour la phase.
2. Résoudre : $x(t) = A\cos\omega_0 t + B\sin\omega_0 t \mp \mu g/\omega_0^2$.
3. Constantes avec $x$ et $\dot x$ au début de la phase.
4. Trouver $t^*$ où $\dot x = 0$, puis $x(t^*)$.
5. Vérifier que la force de rappel vainc le frottement statique : $k\vert x(t^*)\vert > \mu_s mg$. Sinon, la masse s'arrête définitivement.

Chaque demi-période $\pi/\omega_0$, l'amplitude diminue de $2\mu g/\omega_0^2$ (décroissance **linéaire**, contrairement à l'amortissement visqueux).

## Oscillateurs couplés

Plusieurs masses reliées par des ressorts. Exemple : deux masses $m$, ressorts $3k$, $k$, $3k$ :

$$\begin{cases}m\ddot x_1 + 3kx_1 - k(x_2 - x_1) = 0\\ m\ddot x_2 + 3kx_2 - k(x_1 - x_2) = 0\end{cases}$$

On découple avec les **modes propres** $X_1 = x_1 + x_2$ et $X_2 = x_1 - x_2$ :

$$m\ddot X_1 + 3kX_1 = 0, \qquad m\ddot X_2 + 5kX_2 = 0$$

Fréquences propres $\omega_I = \sqrt3\,\omega_0$ (masses en phase) et $\omega_{II} = \sqrt5\,\omega_0$ (en opposition de phase), avec $\omega_0^2 = k/m$.

Un **mode propre** est un mouvement où toutes les parties oscillent sinusoïdalement à la même fréquence. Il y a autant de modes que de ddl. Le mouvement libre général est leur superposition, et les modes sont indépendants (orthogonaux).

## Excitation et résonance

Avec une force $mL\Omega^2\cos\omega t$ sur la première masse, chaque mode reçoit la projection de la force, et depuis le repos :

$$X_1 = \frac{L\Omega^2}{\omega_I^2 - \omega^2}(\cos\omega t - \cos\omega_I t)$$

Si $\omega = \omega_I$, il y a **résonance** et la solution devient $X_1 = \dfrac{L\Omega^2}{2\omega_I}\,t\sin\omega_I t$ : l'amplitude croît linéairement.

Voir aussi [[Équilibre et stabilité]] : linéariser autour d'un équilibre stable donne toujours un oscillateur.
