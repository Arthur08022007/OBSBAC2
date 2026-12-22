# Algo - Guidage sur une courbe mobile

Point qui glisse sur une courbe dont le plan tourne à vitesse $\Omega$ constante autour d'un axe vertical : pendule tournant, cardioïde en rotation (TP 5, exercice 43). C'était la Q2 de plusieurs examens de 2014 à 2017. Cours : [[Mouvement guidé]], [[Composition des vitesses et accélérations]], [[Pendule simple et pendule tournant]].

## Algorithme

1. **Trois repères** : absolu $(\mathbf E_x, \mathbf E_y, \mathbf E_z)$ ; lié au plan tournant $(\mathbf E'_x, \mathbf E'_y, \mathbf E_z)$ de vecteur de Poisson $\boldsymbol\Omega = \Omega\,\mathbf E_z$ ; polaire $(\mathbf e_r, \mathbf e_\theta)$ dans le plan. Origines confondues au point fixe $O$ de l'axe.
2. **ddl** : 2 liaisons (équation de la courbe, appartenance au plan), donc **1 ddl** ($\theta$). La rotation $\Omega t$ est imposée, ce n'est pas un ddl.
3. **Forces** : $m\mathbf g$ ; $\mathbf R_\nu$ et $\mathbf R_\beta$ (la binormale est perpendiculaire au plan tournant).
4. **Newton dans les axes mobiles**, avec $D = \delta/\delta t$ et $D\boldsymbol\Omega = 0$ :
   $$m\left[D^2\mathbf s + 2\,\boldsymbol\Omega\wedge D\mathbf s + \boldsymbol\Omega(\boldsymbol\Omega\cdot\mathbf s) - \Omega^2\mathbf s\right] = m\mathbf g + \mathbf R_\nu + \mathbf R_\beta$$
   Écrire explicitement les termes relatif, de Coriolis et d'entraînement.
5. **Éliminer les réactions** : multiplier par la **vitesse relative** $\mathbf u = D\mathbf s$, tangente à la courbe. Pas par $\dot{\mathbf s}$, qui contient la vitesse d'entraînement perpendiculaire au plan. Coriolis disparaît aussi : $(\boldsymbol\Omega\wedge\mathbf u)\cdot\mathbf u = 0$.
6. **Intégrer** en reconnaissant des dérivées ($\mathbf g$ et $\boldsymbol\Omega$ sont constants dans les axes mobiles) :
   $$\frac12\Vert\mathbf u\Vert^2 + \frac12(\boldsymbol\Omega\cdot\mathbf s)^2 - \frac{\Omega^2}2\Vert\mathbf s\Vert^2 - \mathbf g\cdot\mathbf s = C$$
   Ce **n'est pas** l'énergie absolue : $\mathbf R_\beta$ travaille. C'est un bilan d'énergie relative, avec un potentiel centrifuge $-\frac{\Omega^2}{2}d^2$ où $d$ est la distance à l'axe.
7. **Exprimer en $\theta$** et **adimensionnaliser** ($\tau\propto\Omega t$, un seul paramètre du type $g/(a\Omega^2)$). Voir [[Analyse dimensionnelle et théorème Pi]].
8. **Diagramme de potentiel** pour la valeur de $C$ fixée par les conditions initiales.
9. **Équilibres relatifs** : à chercher dans l'**équation du mouvement** (dériver l'intégrale première, ou projeter sur la tangente), puis $\ddot\theta = \dot\theta = 0$. Puis stabilité : [[Algo - Équilibre et stabilité]].

## Exemple : pendule tournant

Point au bout d'une tige de longueur $a$, plan tournant à $\Omega$. Avec $\omega^2 = g/a$, $n = \Omega^2/\omega^2$, $\tau = \omega t$ :

$$\frac{d^2\theta}{d\tau^2} = \sin\theta\,(n\cos\theta - 1)$$

Équilibres $0$, $\pi$, et $\pm\arccos(1/n)$ si $n > 1$ : c'est la [[Bifurcation]] du cours.

## Exemple : cardioïde en rotation (TP 5)

$r = a(1 + \cos\theta)$, $\theta$ depuis la verticale descendante. Avec les conditions initiales de l'énoncé, $C = 0$ et, pour $\tau = \Omega t/\sqrt2$, $\alpha^2 = g/(2a\Omega^2)$ :

$$\left(\frac{d\theta}{d\tau}\right)^2 + \mathcal V(\theta) = 0, \qquad \mathcal V(\theta) = -(1 + \cos\theta)\sin^2\theta - 4\alpha^2\cos\theta$$

Les zones accessibles sont $\mathcal V\le 0$. Deux extrema supplémentaires $\pm\theta^*$ existent seulement si $\alpha^2 < 1$.

## Pièges

- Multiplier par $\dot{\mathbf s}$ au lieu de $\delta\mathbf s/\delta t$ laisse $\mathbf R_\beta$ dans l'équation.
- Ne pas affirmer la conservation de l'énergie : la réaction binormale travaille. L'examen le demande souvent (« l'énergie est-elle conservée ? »).
- Le potentiel réduit à $C$ fixé sert à lire les zones accessibles ; ses extrema ne sont pas forcément des équilibres. Les équilibres viennent de l'équation générale.
