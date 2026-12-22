# Coordonnées polaires et cylindriques

> **Chapitre 1** · Livre § 1.8.6 · Slides [[Lesson_1.pdf#page=15|Lesson 1, p. 15-17]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=11|syllabus p. 11]] · [[Chapitre 1 - Dynamique du point matériel|retour au chapitre]]

Les plus utilisées en exercice, surtout pour les [[Force centrale|forces centrales]] et le [[Mouvement guidé]].

## Base

$\mathbf e_r$ pointe de l'axe vers le point, $\mathbf e_\theta = \mathbf e_z\wedge\mathbf e_r$. La base tourne avec le [[Vecteur de Poisson]] $\boldsymbol\omega = \dot\theta\,\mathbf e_z$, donc :

$$\dot{\mathbf e}_r = \dot\theta\,\mathbf e_\theta, \qquad \dot{\mathbf e}_\theta = -\dot\theta\,\mathbf e_r$$

## Position, vitesse, accélération

$$\mathbf s = r\,\mathbf e_r + z\,\mathbf e_z$$

$$\dot{\mathbf s} = \dot r\,\mathbf e_r + r\dot\theta\,\mathbf e_\theta + \dot z\,\mathbf e_z$$

$$\ddot{\mathbf s} = (\ddot r - r\dot\theta^2)\,\mathbf e_r + \frac1r\frac{d}{dt}\left(r^2\dot\theta\right)\mathbf e_\theta + \ddot z\,\mathbf e_z$$

On retrouve les coordonnées **polaires** avec $z = \dot z = \ddot z = 0$.

Le terme $\frac1r\frac{d}{dt}(r^2\dot\theta) = r\ddot\theta + 2\dot r\dot\theta$ est celui qui donne directement la conservation du moment cinétique quand la composante orthoradiale de la force est nulle : $r^2\dot\theta = h$.

## Changement de variable $t \to \theta$

Pour obtenir une trajectoire $r(\theta)$ :

$$\frac{dr}{dt} = \frac{dr}{d\theta}\,\dot\theta$$

C'est la base de la formule de Binet (voir [[Force centrale]]).

## Astuces de calcul

- $\dot{\mathbf s}\cdot\ddot{\mathbf s} = \dfrac12\dfrac{d}{dt}\Vert\dot{\mathbf s}\Vert^2$
- $\mathbf s\wedge\ddot{\mathbf s} = \dfrac{d}{dt}(\mathbf s\wedge\dot{\mathbf s})$
- Double produit vectoriel : $\mathbf a\wedge(\mathbf b\wedge\mathbf c) = \mathbf b(\mathbf a\cdot\mathbf c) - \mathbf c(\mathbf a\cdot\mathbf b)$
- $(\mathbf a\wedge\mathbf b)\cdot\mathbf a = 0$
- Terme en $\dot z^2$ dans l'équation : $\ddot z = \dfrac12\dfrac{d}{dz}(\dot z^2)$, puis on résout pour $v^2(z) = \dot z^2$.

## Coordonnées sphériques

$\theta$ est la **colatitude** (angle depuis $\mathbf e_z$) et $\varphi$ l'azimut :

$$\mathbf s = r\,\mathbf e_r, \qquad \dot{\mathbf s} = \dot r\,\mathbf e_r + r\dot\theta\,\mathbf e_\theta + r\dot\varphi\sin\theta\,\mathbf e_\varphi$$

$$\ddot{\mathbf s} = \left(\ddot r - r\dot\theta^2 - r\dot\varphi^2\sin^2\theta\right)\mathbf e_r + \left(r\ddot\theta + 2\dot r\dot\theta - r\dot\varphi^2\sin\theta\cos\theta\right)\mathbf e_\theta + \left(r\ddot\varphi\sin\theta + 2\dot r\dot\varphi\sin\theta + 2r\dot\theta\dot\varphi\cos\theta\right)\mathbf e_\varphi$$

Attention : $\theta$ n'a pas le même sens qu'en cylindriques, où c'est l'azimut.
