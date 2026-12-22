# Loi de frottement

> **Chapitre 1** · Livre § 1.5 et 4.11, p. 220 · Slides [[Slides_7_2020.pdf#page=10|7 (2020), p. 10-12]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=115|syllabus p. 115]] · [[Chapitre 1 - Dynamique du point matériel|retour au chapitre]]

## Frottement sec : modèle de Coulomb

Le solide I et le solide II se touchent en $K$. La **vitesse de glissement** de II par rapport à I est $\mathbf v_{21} = \mathbf v_{K_2} - \mathbf v_{K_1}$. La force $\mathbf G_{12}$ exercée par I sur II se décompose en deux parties (voir [[Contact entre deux solides et liaisons]]) :

$$\mathbf G_{12} = \mathbf G_{12}^{\perp} + \mathbf G_{12}^{/\!/}$$

- $\mathbf G_{12}^{\perp}$, perpendiculaire à $\mathbf v_{21}$ (selon la normale $\mathbf n_{12}$), **impose la contrainte cinématique** ;
- $\mathbf G_{12}^{/\!/}$, selon $-\mathbf v_{21}$, est **associée au frottement**.

$$\begin{cases}\mathbf G_{12}^{/\!/} = -\mu\,\Vert\mathbf G_{12}^{\perp}\Vert\,\dfrac{\mathbf v_{21}}{\Vert\mathbf v_{21}\Vert} & \text{si } \mathbf v_{21}\neq\mathbf 0\\[3mm] \Vert\mathbf G_{12}^{/\!/}\Vert\le\mu_s\,\Vert\mathbf G_{12}^{\perp}\Vert & \text{si } \mathbf v_{21} = \mathbf 0\end{cases}$$

$\mu$ est indépendant de l'aire de contact et de $\Vert\mathbf v_{21}\Vert$. Il dépend des matières en contact, du fini de surface et des déformations réelles.

> [!info] $\mu$ ou $\mu_s$ ?
> Les slides de 2020 et plusieurs examens écrivent $\mu$ dans les deux cas. Quand l'énoncé distingue les deux (janvier 2026), $\mu_s$ est le coefficient **statique**, pour l'inégalité, et $\mu$ le coefficient **dynamique**, pour la loi de glissement.

## Écriture en exercice

Solide sur un support, avec $\mathbf R = N\,\mathbf e_y + T\,\mathbf e_x$ appliquée en $K$ :

$$T\,\mathbf e_x = -\mu\,\vert N\vert\,\frac{\mathbf v_K}{\Vert\mathbf v_K\Vert}\ \text{ si } \mathbf v_K\neq\mathbf 0, \qquad \vert T\vert\le\mu_s\,\vert N\vert\ \text{ si } \mathbf v_K = \mathbf 0$$

où $\mathbf v_K$ est la vitesse de glissement, à calculer **par rapport au support** s'il bouge. En pratique, on fait une hypothèse sur le régime (et sur le signe de $\mathbf v_K$), on résout, puis on vérifie que le résultat est compatible avec l'hypothèse.

## Frottement et rotation relative

Pour un contact **surfacique**, la vitesse relative de rotation $\boldsymbol\Omega_{21} = \boldsymbol\Omega_2 - \boldsymbol\Omega_1$ crée aussi un couple de frottement (un livre qui pivote sur une table) :

$$\begin{cases}\mathbf M_{12}^{/\!/} = -\mu_\Omega\,\Vert\mathbf G_{12}^{\perp}\Vert\,\dfrac{\boldsymbol\Omega_{21}}{\Vert\boldsymbol\Omega_{21}\Vert} & \text{si } \boldsymbol\Omega_{21}\neq\mathbf 0\\[3mm] \Vert\mathbf M_{12}^{/\!/}\Vert\le\mu_\Omega\,\Vert\mathbf G_{12}^{\perp}\Vert & \text{si } \boldsymbol\Omega_{21} = \mathbf 0\end{cases}$$

$[\mu_\Omega] = L$ : ce coefficient dépend de l'aire de contact. Contact ponctuel : $\mu_\Omega = 0$.

## Frottement fluide

- Visqueux, vitesses faibles : $\mathbf F = -c\,\dot{\mathbf s}$. Donne l'[[Oscillateurs|oscillateur amorti]].
- Quadratique, vitesses élevées : $\mathbf F = -k\Vert\dot{\mathbf s}\Vert\,\dot{\mathbf s}$. On traite le terme en $\dot z^2$ avec $\ddot z = \frac12\frac{d}{dz}(\dot z^2)$ (voir [[Chute libre et projectile]]).

## Bilan d'énergie

Puissance totale des forces de contact entre I et II :

$$\mathcal P_{I+II} = -\mu\,\Vert\mathbf v_{21}\Vert\,\Vert\mathbf G_{12}^{\perp}\Vert - \mu_\Omega\,\Vert\boldsymbol\Omega_{21}\Vert\,\Vert\mathbf G_{12}^{\perp}\Vert\le 0$$

Le frottement est dissipatif (voir [[Forces conservatives]]) : en présence de glissement, l'énergie n'est pas conservée et on ne peut pas utiliser la méthode 1 de [[Méthode - solide]]. En [[Roulement sans glissement]] avec contact ponctuel, cette puissance est nulle.
