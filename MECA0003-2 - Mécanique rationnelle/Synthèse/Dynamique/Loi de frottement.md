# Loi de frottement

## Frottement sec (Coulomb)

Quand deux éléments matériels sont en contact :

1. La composante normale $N$ de la réaction ne dépend pas des propriétés de frottement.
2. Toute vitesse de glissement provoque une force tangentielle opposée, dont la norme est proportionnelle à $\vert N\vert$, avec le coefficient $\mu$. Elle ne dépend pas de l'aire de contact.

$$\begin{cases}\mathbf T = -\mu\,\vert N\vert\,\dfrac{\mathbf v_{\text{rel}}}{\Vert\mathbf v_{\text{rel}}\Vert} & \text{si } \mathbf v_{\text{rel}}\neq\mathbf 0 \text{ (glissement, } \mu \text{ dynamique)}\\[2mm] \Vert\mathbf T\Vert\le\mu_s\,\vert N\vert & \text{si } \mathbf v_{\text{rel}} = \mathbf 0 \text{ (adhérence, } \mu_s \text{ statique)}\end{cases}$$

$\mathbf v_{\text{rel}}$ est la vitesse du point de contact par rapport à la surface. Entre deux solides, c'est la vitesse de glissement $\dot{\mathbf s}_{K_1} - \dot{\mathbf s}_{K_2}$ (voir [[Roulement sans glissement]]).

Pour un contact surfacique, la rotation relative autour de la normale crée aussi un **couple de frottement**, avec un coefficient $\mu_\Omega$ : $\mathbf M_\parallel = -\mu_\Omega\vert N\vert\,\boldsymbol\Omega/\Vert\boldsymbol\Omega\Vert$.

En pratique, on fait une hypothèse sur le signe de la vitesse, on résout, puis on vérifie que le résultat est compatible avec l'hypothèse.

Exemple de piège : une barre posée sur le coin d'une table glisse dès que le rapport composante tangentielle / composante normale de la réaction atteint $\mu$.

## Frottement fluide

- Visqueux (Stokes), vitesses faibles : $\mathbf F = -c\,\dot{\mathbf s}$. Donne l'[[Oscillateurs|oscillateur amorti]].
- Quadratique, vitesses élevées : $\mathbf F = -k\Vert\dot{\mathbf s}\Vert\,\dot{\mathbf s}$. On traite le terme en $\dot z^2$ avec $\ddot z = \frac12\frac{d}{dz}(\dot z^2)$ (voir [[Chute libre et projectile]]).

## Bilan d'énergie

Le frottement est une force dissipative (voir [[Forces conservatives]]). En présence de glissement, l'énergie n'est pas conservée et on ne peut pas utiliser la méthode 1 de [[Méthode - solide]].
