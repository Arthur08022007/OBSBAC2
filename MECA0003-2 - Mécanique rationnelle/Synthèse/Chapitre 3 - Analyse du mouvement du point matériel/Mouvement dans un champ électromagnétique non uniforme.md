# Mouvement dans un champ électromagnétique non uniforme

> **Chapitre 3** · Livre § 3.10, p. 176 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=68|syllabus p. 68]] · [[Chapitre 3 - Analyse du mouvement du point matériel|retour au chapitre]]

Prolongement de [[Mouvement dans un champ électromagnétique]] : la charge se déplace dans un champ magnétique $\mathbf B(\mathbf s)$ qui dépend de la position. C'est le modèle des **aurores boréales**.

$$m\ddot{\mathbf s} = q\,\dot{\mathbf s}\wedge\mathbf B(\mathbf s)$$

## Ce qui reste vrai

La force est toujours perpendiculaire à la vitesse : $\Vert\dot{\mathbf s}\Vert$ est **constante**. Les composantes parallèle et perpendiculaire au champ local peuvent par contre s'échanger.

## Champ dipolaire

En coordonnées cylindriques d'axe $\mathbf e_z$, le champ d'un dipôle placé en $O$ s'écrit :

$$\mathbf B = \nabla U_B, \qquad U_B = -\frac{k\,z}{(r^2 + z^2)^{3/2}}$$

Le mouvement combine trois effets :

1. **gyration** rapide autour d'une ligne de champ ;
2. mouvement **longitudinal** le long de cette ligne ;
3. **dérive** lente d'une ligne de champ à l'autre.

**Point miroir.** Quand les lignes de champ convergent (près des pôles), la composante longitudinale peut s'annuler puis changer de signe, alors que la vitesse totale reste la même. La particule fait alors des allers-retours entre les deux hémisphères. Celles qui descendent assez bas avant de rebrousser heurtent l'atmosphère : ce sont les aurores.

> [!note] Complément personnel, absent des slides et du syllabus
> Le champ est de révolution autour de $\mathbf e_z$. La composante selon $\mathbf e_\theta$ de l'équation du mouvement s'intègre donc exactement :
>
> $$r^2\dot\theta + \frac{qk}{m}\,\frac{r^2}{(r^2 + z^2)^{3/2}} = \text{cte}$$
>
> Avec $\Vert\dot{\mathbf s}\Vert$ constante, cela fait deux [[Intégrales premières]] pour 3 ddl. En général, il faut finir numériquement.
