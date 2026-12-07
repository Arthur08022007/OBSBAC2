# Pendule plan et centre de percussion

## Pendule plan (pendule composé)

Solide de masse $m$ qui oscille autour d'un axe horizontal fixe $O$, son centre d'inertie $C$ à la distance $a$ de l'axe. Moment central d'inertie autour de l'axe : $J_C$. Le [[Théorème II - moment cinétique]] en $O$, avec le transport $J_O = J_C + ma^2$, donne :

$$(ma^2 + J_C)\,\ddot\theta + mga\sin\theta = 0$$

Petites oscillations : $\ddot\theta + \omega^2\theta = 0$ avec $\omega^2 = \dfrac{mga}{ma^2 + J_C}$.

Par analogie avec le [[Pendule simple et pendule tournant|pendule simple]], sa **longueur équivalente** est :

$$l = \frac{ma^2 + J_C}{ma} = a + \frac{J_C}{ma} > a$$

## Centre de percussion

Le **centre de percussion** est le point où l'on peut appliquer des forces arbitrairement grandes, comme les forces impulsionnelles d'un choc, **sans provoquer de réaction aux appuis**. Pour le pendule plan, il est sur la droite $OC$, à la distance $l$ de l'axe : une impulsion perpendiculaire à $OC$ en ce point ne modifie pas la réaction en $O$.

### Boule de billard

Boule de rayon $a$ en RSG, frappée horizontalement par une impulsion $F(t)$ à la hauteur $h$ au-dessus de $C$. Le théorème I et le théorème II en $C$, avec la condition de RSG, donnent le frottement :

$$T = \frac{mah - J_C}{ma^2 + J_C}\,F(t)$$

Si $F$ est très grand, $T$ l'est aussi et la boule glisse, **sauf** si $mah = J_C$ :

$$h = \frac{J_C}{ma} = \frac25 a$$

En frappant la boule à $2a/5$ au-dessus du centre, on lui donne une translation et une rotation compatibles avec le roulement sans glissement, sans que le frottement au contact n'ait à intervenir.

### Raquette de tennis

Le centre de percussion est le point du tamis où frapper la balle pour ne pas créer de réaction importante dans le poignet.

C'est une question de théorie fréquente (voir [[Questions de théorie]]).
