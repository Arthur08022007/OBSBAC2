# Mouvement dans un champ électromagnétique

> **Chapitre 1** · Livre § 1.4, p. 14 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=8|syllabus p. 8]] · [[Chapitre 1 - Dynamique du point matériel|retour au chapitre]]

Force de Lorentz sur une charge $q$ : $\mathbf F = q(\mathbf E + \dot{\mathbf s}\wedge\mathbf B)$. On néglige le poids et on suppose $\mathbf E$ et $\mathbf B$ uniformes et constants.

## Bilan de puissance

$$\mathcal P = q\mathbf E\cdot\dot{\mathbf s} + q(\dot{\mathbf s}\wedge\mathbf B)\cdot\dot{\mathbf s} = q\mathbf E\cdot\dot{\mathbf s}$$

La force magnétique ne travaille jamais. Sans champ électrique, $\Vert\dot{\mathbf s}\Vert$ est constante : seule la direction change.

## Champ électrique seul

$\ddot{\mathbf s} = \dfrac{q}{m}\mathbf E$ : accélération constante, donc trajectoire parabolique ou rectiligne, comme en [[Chute libre et projectile]] avec $\mathbf g\to q\mathbf E/m$.

## Champ magnétique seul

Avec $\mathbf B = B\,\mathbf e_z$ et la **pulsation cyclotron** $\omega_c = \dfrac{qB}{m}$ :

$$\ddot{\mathbf s} = -\omega_c\,\mathbf e_z\wedge\dot{\mathbf s}$$

C'est la [[Vecteur de Poisson|formule de Poisson]] : le vecteur vitesse tourne autour de $\mathbf e_z$ à la vitesse $-\omega_c$.

- Composante parallèle à $\mathbf B$ : $\dot z$ constante.
- Composante perpendiculaire $v_\perp$, de norme constante : cercle de rayon $a = \dfrac{m\,v_\perp}{\vert q\vert B}$ (avec $B > 0$), parcouru en $T = \dfrac{2\pi}{\vert\omega_c\vert}$. La période ne dépend pas de la vitesse.
- Au total : une **hélice** d'axe parallèle à $\mathbf B$, de pas $\vert\dot z\vert\,T$. Si $q > 0$, la rotation est horlogère vue depuis la pointe de $\mathbf B$.

## Champs électrique et magnétique

On décompose $\mathbf E = \mathbf E_\perp + E_{/\!/}\,\mathbf e_z$.

- Selon $\mathbf B$ : mouvement uniformément accéléré, $\ddot z = qE_{/\!/}/m$.
- Dans le plan perpendiculaire, on cherche une vitesse constante $\mathbf v_d$ qui annule la force, $\mathbf E_\perp + \mathbf v_d\wedge\mathbf B = \mathbf 0$ :

$$\mathbf v_d = \frac{\mathbf E\wedge\mathbf B}{\Vert\mathbf B\Vert^2}$$

Dans les axes animés de $\mathbf v_d$, il ne reste que la rotation à $-\omega_c$. Le mouvement est une **dérive** à vitesse $\mathbf v_d$, indépendante de $q$ et de $m$, superposée à un mouvement circulaire (trajectoire cycloïdale).

Si $\mathbf E$ est perpendiculaire à $\mathbf B$ et **tourne** à la pulsation $-\omega_c$, il reste en phase avec la vitesse : c'est une **résonance**, $v_\perp$ croît linéairement (même mécanisme que pour les [[Oscillateurs]]).

## Suite

Champ magnétique qui varie dans l'espace : [[Mouvement dans un champ électromagnétique non uniforme]].
