# Chute libre et projectile

> **Chapitre 1** · Livre § 1.3 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=7|syllabus p. 7]] · [[Chapitre 1 - Dynamique du point matériel|retour au chapitre]]

Point libre de se déplacer dans toutes les directions : il n'y a **pas de force de liaison**. Il est soumis à son poids $m\mathbf g$, et éventuellement à une résistance du milieu (voir [[Loi de frottement]]).

## Démarche

1. Lister les forces (voir [[Forces appliquées et forces de liaison]]).
2. Écrire Newton : $m\ddot{\mathbf s} = \sum\mathbf F$ (voir [[Lois de Newton]]).
3. Intégrer deux fois, constantes fixées par les conditions initiales. Si l'équation est **linéaire**, la solution est la somme d'une solution homogène et d'une solution particulière (théorème de structure).
4. Projeter sur les axes pour répondre aux questions.

## Projectile sans frottement

$\ddot{\mathbf s} = \mathbf g = -g\,\mathbf e_z$, vitesse initiale $v_0$ faisant un angle $\alpha$ avec l'horizontale :

$$x(t) = v_0\cos\alpha\; t, \qquad z(t) = v_0\sin\alpha\; t - \frac12 g t^2$$

| On cherche | Condition |
| --- | --- |
| Trajectoire | éliminer $t$ entre $x(t)$ et $z(t)$ : $z = x\tan\alpha - \dfrac{g\,x^2}{2v_0^2\cos^2\alpha}$ (parabole) |
| Hauteur maximale $H$ | $\dot z = 0$ : $H = \dfrac{v_0^2\sin^2\alpha}{2g}$ |
| Temps de vol $\tau$ | $z(\tau) = 0$ : $\tau = \dfrac{2v_0\sin\alpha}{g}$ |
| Portée $D$ | $z(D) = 0$ : $D = \dfrac{v_0^2\sin 2\alpha}{g}$ |

## Avec résistance du milieu

- Linéaire $-c\dot{\mathbf s}$ : équation linéaire à coefficients constants, solution exponentielle. Vitesse limite $mg/c$.
- Quadratique, mouvement vertical : $\ddot z = g - k\dot z^2$. On utilise $\ddot z = \frac12\frac{d}{dz}(\dot z^2)$, d'où $\frac{d}{dz}(\dot z^2) + 2k\,\dot z^2 = 2g$, linéaire en $v^2(z) = \dot z^2$. Vitesse limite $\sqrt{g/k}$.

## Rappel : équations linéaires à coefficients constants

Pour $a y'' + b y' + c y = 0$, racines $r_1$, $r_2$ de $ar^2 + br + c = 0$ :

| Racines | Solution |
| --- | --- |
| réelles distinctes | $C_1 e^{r_1 x} + C_2 e^{r_2 x}$ |
| double $r$ | $(C_1 + C_2 x)\,e^{rx}$ |
| complexes $\alpha\pm i\beta$ | $e^{\alpha x}(C_1\cos\beta x + C_2\sin\beta x)$ |

Second membre $G(x)$ : on essaie une solution particulière de la même forme ($P(x)\to Q(x)$, $e^{kx}P(x)\to e^{kx}Q(x)$, $e^{kx}P(x)\cos mx\to e^{kx}(Q\cos mx + R\sin mx)$). Si elle est déjà solution de l'homogène, on la multiplie par $x$.

## Chute avec résistance linéaire : solution complète

$m\ddot{\mathbf s} = m\mathbf g - c\,\dot{\mathbf s}$. Avec la constante de temps $T_r = m/c$ :

$$\dot{\mathbf s}(t) = T_r\,\mathbf g + (\mathbf v_0 - T_r\,\mathbf g)\,e^{-t/T_r}, \qquad \mathbf s(t) = \mathbf s_0 + T_r\,\mathbf g\,t + T_r(\mathbf v_0 - T_r\,\mathbf g)\left(1 - e^{-t/T_r}\right)$$

La vitesse limite $T_r\,\mathbf g$ ne dépend pas de $\mathbf v_0$. La même équation réapparaît pour une boule de neige qui absorbe de la matière au repos (voir [[Système à masse variable]]).
