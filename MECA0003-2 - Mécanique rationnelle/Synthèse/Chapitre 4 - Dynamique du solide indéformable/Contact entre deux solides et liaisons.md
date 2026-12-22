# Contact entre deux solides et liaisons

> **Chapitre 4** · Livre § 4.11, p. 220 · Slides [[Slides_7_2020.pdf#page=7|7 (2020), p. 7-14]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=115|syllabus p. 115]] · [[Chapitre 4 - Dynamique du solide indéformable|retour au chapitre]]

## Mouvement relatif au contact

Les solides I et II se touchent en $K$. $K_1$ et $K_2$ sont les points **matériels** de I et de II situés en $K$ à cet instant. $\mathbf n_{12}$ est la normale dirigée de I vers II.

- **Vitesse de glissement** : $\mathbf v_{21} = \mathbf v_{K_2} - \mathbf v_{K_1}$
- **Vitesse relative de rotation** : $\boldsymbol\Omega_{21} = \boldsymbol\Omega_2 - \boldsymbol\Omega_1$

| Situation | Condition |
| --- | --- |
| Pas d'interpénétration | $\mathbf v_{21}\cdot\mathbf n_{12}\ge 0$ |
| Contact maintenu, avec glissement | $\mathbf v_{21}\cdot\mathbf n_{12} = 0$ |
| [[Roulement sans glissement]] | $\mathbf v_{21} = \mathbf 0$, soit $\mathbf v_{K_2} = \mathbf v_{K_1}$ |

$\boldsymbol\Omega_{21}$ se décompose en **pivotement** (composante selon la normale) et **roulement** (composante tangente).

## Forces de contact

$\mathbf L_{12}$ est la force par unité de surface exercée **par I sur II** :

$$\mathbf G_{12} = \int_{\mathcal A}\mathbf L_{12}\,d\mathcal A = -\mathbf G_{21}, \qquad \mathbf M_{12}^K = \int_{\mathcal A}\mathbf r\wedge\mathbf L_{12}\,d\mathcal A = -\mathbf M_{21}^K$$

$$\mathbf G_{12} = \mathbf G_{12}^{\perp} + \mathbf G_{12}^{/\!/}, \qquad \mathbf M_{12} = \mathbf M_{12}^{\perp} + \mathbf M_{12}^{/\!/}$$

Les parties $\perp$, perpendiculaires à $\mathbf v_{21}$ et à $\boldsymbol\Omega_{21}$, **imposent les contraintes cinématiques**. Les parties $/\!/$, opposées à $\mathbf v_{21}$ et à $\boldsymbol\Omega_{21}$, sont **associées au frottement** et suivent la [[Loi de frottement]].

Le contact exige que I **pousse** II : $\mathbf G_{12}\cdot\mathbf n_{12} > 0$. Si cette valeur s'annule, les solides décollent.

## Puissance développée

$$\mathcal P_{I} = \mathbf v_{K_1}\cdot\mathbf G_{21} + \boldsymbol\Omega_1\cdot\mathbf M_{21}^K, \qquad \mathcal P_{II} = \mathbf v_{K_2}\cdot\mathbf G_{12} + \boldsymbol\Omega_2\cdot\mathbf M_{12}^K$$

$$\mathcal P_{I+II} = \mathbf v_{21}\cdot\mathbf G_{12} + \boldsymbol\Omega_{21}\cdot\mathbf M_{12}^K = -\mu\,\Vert\mathbf v_{21}\Vert\,\Vert\mathbf G_{12}^{\perp}\Vert - \mu_\Omega\,\Vert\boldsymbol\Omega_{21}\Vert\,\Vert\mathbf G_{12}^{\perp}\Vert$$

La dernière égalité suppose que les deux frottements suivent le modèle de Coulomb avec mouvement relatif. L'expression ne dépend pas du repère : seules les vitesses relatives interviennent.

**Liaison parfaite** : $\mathcal P_{I+II} = 0$. C'est le cas d'un contact sans frottement, ou d'un contact ponctuel ($\mu_\Omega = 0$) sans glissement ($\mathbf v_{21} = \mathbf 0$).

> [!warning] Puissance sur un seul solide
> Même en roulement sans glissement, la réaction d'un support **mobile** peut travailler sur le solide étudié. Seule la somme I + II est nulle.

## Liaisons usuelles

$\mathbf e$ est l'axe de la liaison, $\mathbf R$ la réaction, $\mathbf C_R$ le couple de réaction et $\mathbf C_f$ le couple de frottement.

| Liaison | Exemple | ddl | Contrainte ($\perp$) | Frottement ($/\!/$) |
| --- | --- | --- | --- | --- |
| **Pivot** | tambour de lave-linge | 1 rotation $\dot\theta\,\mathbf e$ | $\mathbf R$ quelconque, $\mathbf C_R\perp\mathbf e$ | $\mathbf C_f = -\mu_\Omega\Vert\mathbf R\Vert\,\mathrm{sgn}(\dot\theta)\,\mathbf e$ |
| **Glissière** | ascenseur | 1 translation $\dot x\,\mathbf e$ | $\mathbf R\perp\mathbf e$, $\mathbf C_R$ quelconque | $\mathbf F_f = -\mu\Vert\mathbf R\Vert\,\mathrm{sgn}(\dot x)\,\mathbf e$ |
| **Pivot glissant** | piston dans un cylindre | 1 translation + 1 rotation | $\mathbf R\perp\mathbf e$, $\mathbf C_R\perp\mathbf e$ | les deux ci-dessus |
| **Rotule** | fémur et os iliaque | 3 rotations $\boldsymbol\Omega$ | $\mathbf R$ quelconque, pas de couple | $\mathbf C_f = -\mu_\Omega\Vert\mathbf R\Vert\,\dfrac{\boldsymbol\Omega}{\Vert\boldsymbol\Omega\Vert}$ |

À retenir : **chaque ddl supprimé ajoute une inconnue de réaction**. Le total (ddl + composantes de contrainte) vaut toujours 6.
