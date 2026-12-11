# Algo - Solide sur un support en mouvement imposé

Le solide roule ou est suspendu sur quelque chose dont le mouvement est **donné** : barre qui tourne à $\Omega$ constant (janvier 2026), nacelle de grande roue (août 2026), nacelle sous un câble accéléré (TP 11, exercice 92). Le support n'est pas étudié : son mouvement est une donnée. Suit le [[Algo - Squelette d'une Q3 solide]].

## Algorithme

1. **ddl** : le point d'attache ou de contact suit un mouvement connu. Nacelle : 3 − 2 (point d'attache imposé) = 1 ddl, l'angle $\theta$. Disque sur barre tournante : 3 − 2 (contact et RSG) = 1 ddl ($x$ et $\varphi$, liés).
2. **Repère lié au support** : $(\mathbf e_x, \mathbf e_y)$ tournant à $\Omega\,\mathbf E_z$ (ou $\mathbf e_1, \mathbf e_2$ pour la roue), plus la base du solide.
3. **Position de $C$ depuis le point fixe $O$**, puis vitesse par Poisson :
   - disque sur barre : $\mathbf s_C = x\,\mathbf e_x + a\,\mathbf e_y$, $\dot{\mathbf s}_C = (\dot x - a\Omega)\mathbf e_x + x\Omega\,\mathbf e_y$ ;
   - nacelle de grande roue : $\mathbf s_C = a\,\mathbf e_1 + \ell\,\mathbf e_r$, $\dot{\mathbf s}_C = a\Omega\,\mathbf e_2 + \ell\dot\theta\,\mathbf e_\theta$.
4. **RSG sur un support mobile** : égaler la vitesse du point du solide en $K$ à celle du **point du support** en $K$, qui n'est pas nulle. Barre : $\dot{\mathbf s}_K^{\text{barre}} = x\Omega\,\mathbf e_y$, d'où $\dot x - a\Omega + a\dot\varphi = 0$.
5. **Forces** : poids, réaction au contact ou à l'attache (direction inconnue).
6. **Th. I** dans le repère absolu, en dérivant $\dot{\mathbf s}_C$ avec Poisson. Les termes $-x\Omega^2$ (centripète) et $2\dot x\Omega$ (Coriolis) apparaissent seuls.
7. **Th. II en $C$**, axes **parallèles à des axes inertiels** (le préciser, l'examen le demande).
8. **Énergie** : la réaction **travaille** car son point d'application bouge : $\mathbf R\cdot\dot{\mathbf s}_K = Nx\Omega\neq 0$ ou $\mathbf R\cdot a\Omega\,\mathbf e_2\neq 0$. L'énergie **n'est pas conservée**. Ne pas utiliser le Th. III.
9. **Éliminer** les réactions entre Th. I et Th. II pour obtenir l'équation en une seule variable. Elle contient souvent un **second membre en $t$** (le support tourne) : EDO linéaire non homogène.
10. **Loi du mouvement** : solution homogène + solution particulière, constantes par les conditions initiales. Puis validité du RSG à $t = 0$ ($\vert T\vert\le\mu_sN$ et $N > 0$).

## Exemple : disque sur une barre tournante (janvier 2026)

$J_C = \frac12ma^2$, barre horizontale à $t = 0$, disque au repos sur la barre en $x = d$.

- Th. I : $m(\ddot x - x\Omega^2)\mathbf e_x + m(2\dot x\Omega - a\Omega^2)\mathbf e_y = -mg\,\mathbf E_y + N\mathbf e_y + T\mathbf e_x$.
- Th. II : $\frac{ma}{2}\ddot\varphi = T$, avec le RSG : $T = -\frac m2\ddot x$.
- Équation : $\ddot x - \frac23\Omega^2x = -\frac23g\sin\Omega t$.
- Solution : $x = d\,\mathrm{ch}\left(\sqrt{\tfrac23}\Omega t\right) - \dfrac{\sqrt6\,g}{5\Omega^2}\mathrm{sh}\left(\sqrt{\tfrac23}\Omega t\right) + \dfrac{2g}{5\Omega^2}\sin\Omega t$.
- RSG initial possible si $\dfrac{d\Omega^2}{3}\le\mu_s(g - a\Omega^2)$, avec $g > a\Omega^2$ pour garder le contact.

## Exemple : nacelle de grande roue (août 2026)

Roue de rayon $a$ à $\Omega$ constant, nacelle de masse $m$, $C$ à $\ell$ du point d'attache, $J_C$.

$$(J_C + m\ell^2)\ddot\theta + m\ell g\sin\theta = m\ell a\Omega^2\sin(\Omega t - \theta)$$

Roue fixe : pendule composé, $\mathcal T = 2\pi\sqrt{\dfrac{\ell}{g}\left(1 + \dfrac{J_C}{m\ell^2}\right)}$, plus long que le pendule simple car une partie de l'énergie va dans la rotation autour de $C$.

## Exemple : nacelle sous un câble accéléré (TP 11)

Point d'attache d'accélération constante $a$, $C$ à la distance $h$ du point d'attache. Équilibre relatif : $a\cos\theta^* + g\sin\theta^* = 0$, soit $\theta^* = -\arctan(a/g)$ (la nacelle penche vers l'arrière). Petites oscillations autour de $\theta^*$, marginalement stables :

$$\mathcal T = 2\pi\sqrt{\frac{J_C + mh^2}{mh\sqrt{a^2 + g^2}}}$$

C'est un pendule composé dans la pesanteur apparente $\sqrt{a^2 + g^2}$ du repère du câble.

## Pièges

- Le RSG sur un support mobile n'est **pas** $\mathbf v_K = 0$.
- Dériver $\mathbf e_x$, $\mathbf e_y$ du repère tournant avec $\Omega$, et $\mathbf e_r$, $\mathbf e_\theta$ du solide avec $\dot\theta$ ou $\dot\varphi$.
- L'angle entre deux repères qui tournent (ici $\Omega t - \theta$) se lit sur un dessin soigné.
