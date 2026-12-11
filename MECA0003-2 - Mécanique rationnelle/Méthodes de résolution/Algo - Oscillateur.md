# Algo - Oscillateur

Masse-ressort avec amortissement fluide ou frottement sec. Source : TP 2. Cours : [[Oscillateurs]].

## Algorithme commun

1. **Origine à la longueur naturelle** du ressort (ou à l'équilibre statique si un poids agit dans l'axe).
2. **Forces** : rappel $-kx\,\mathbf e_x$, amortissement $-c\dot x\,\mathbf e_x$ ou frottement sec $T\,\mathbf e_x$, poids, réaction normale $N$.
3. **Newton projeté** sur l'axe du mouvement, et sur la normale pour obtenir $N$.
4. **Forme canonique** : diviser par $m$, faire apparaître $\omega_0^2 = k/m$.
5. Choisir la branche ci-dessous.

## Branche A : amortissement fluide

$\ddot x + 2\zeta\omega_0\dot x + \omega_0^2 x = 0$, avec $\zeta = c/(2\sqrt{km})$.

1. Polynôme caractéristique $\lambda^2 + 2\zeta\omega_0\lambda + \omega_0^2 = 0$.
2. Selon $\zeta$ : $< 1$ oscillations amorties de pulsation $\omega_0\sqrt{1-\zeta^2}$ ; $= 1$ critique, $(C_1 + C_2t)e^{-\omega_0 t}$ ; $> 1$ deux exponentielles réelles négatives.
3. Constantes avec $x(0)$, $\dot x(0)$.
4. Bilan d'énergie : $\frac{d}{dt}\left(\frac12 m\dot x^2 + \frac12 kx^2\right) = -c\dot x^2\le 0$.
5. Avec une force harmonique $mf\cos\omega t$ : ajouter une solution particulière en $A\cos\omega t + B\sin\omega t$.

## Branche B : frottement sec (par phases)

1. **Supposer un signe** de $\dot x$ pour la phase : $T = -\mu N\,\mathrm{sgn}(\dot x)$, avec $N = mg$ sur un sol horizontal.
2. **Résoudre** $\ddot x + \omega_0^2 x = \mp\mu g$ : oscillation harmonique autour du **centre décalé** $x_c = \mp\mu g/\omega_0^2$.
3. **Fin de phase** : premier instant $t^* > 0$ où $\dot x = 0$ (une demi-période $\pi/\omega_0$ plus tard), position $x(t^*)$.
4. **Test d'arrêt** : à $\dot x = 0$, la masse repart seulement si $k\vert x(t^*)\vert > \mu_s mg$. Sinon, elle reste immobile définitivement.
5. **Raccordement** : $x(t^*)$ et $\dot x = 0$ deviennent les conditions initiales de la phase suivante, avec le signe opposé.
6. Bilan : l'amplitude diminue de $2\mu g/\omega_0^2$ par demi-période (décroissance **linéaire**), et le mouvement s'arrête en un nombre **fini** d'oscillations.

## Pièges

- À l'arrêt, la loi de glissement ne s'applique pas : c'est l'inégalité $\vert T\vert\le\mu_s N$ qui décide.
- Écrire le frottement avec $\mathrm{sgn}(\dot x)$ et non avec un signe fixé à la main.
- L'amortissement fluide ne s'arrête jamais en temps fini ; le frottement sec, oui.
