# Équilibrage des systèmes tournants

> **Chapitre 6** · Livre § 6.5.3, p. 311 · Slides [[Slides_XI_2020.pdf#page=9|XI (2020), p. 9-11]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=195|syllabus p. 195]] · [[Chapitre 6 - Mouvement des solides dans l'espace|retour au chapitre]]

Un solide tourne autour d'un axe fixe porté par deux appuis (une roue, un rotor). S'il est mal équilibré, les appuis subissent des forces et des couples qui tournent avec lui et croissent comme $\dot\theta^2$.

## Définitions (question de théorie)

> [!important]
> - **Équilibrage statique** : veiller à ce que le **centre d'inertie** du système soit **situé sur l'axe de rotation**.
> - **Équilibrage dynamique** : veiller à ce que l'**axe de rotation** corresponde à un **axe principal d'inertie** du système.

## Mise en place

Axes $\mathbf e_1, \mathbf e_2, \mathbf e_3$ liés au solide, $\mathbf e_1$ selon l'axe de rotation : $\boldsymbol\omega = \dot\theta\,\mathbf e_1$ et $\mathbf c = a\,\mathbf e_2$. Réaction totale des appuis $\mathbf R = \mathbf R_I + \mathbf R_{II}$, couple moteur $C_M$ et couples de réaction $C_R^2$, $C_R^3$.

## Équilibrage statique ([[Théorème I - quantité de mouvement]])

$$m\ddot{\mathbf c} = -ma\dot\theta^2\,\mathbf e_2 + ma\ddot\theta\,\mathbf e_3 = m\mathbf g + \mathbf R \quad\Rightarrow\quad \begin{cases}\mathbf R\cdot\mathbf e_1 = -m\mathbf g\cdot\mathbf e_1\\ \mathbf R\cdot\mathbf e_2 = -m\mathbf g\cdot\mathbf e_2 - ma\dot\theta^2\\ \mathbf R\cdot\mathbf e_3 = -m\mathbf g\cdot\mathbf e_3 + ma\ddot\theta\end{cases}$$

Les termes parasites disparaissent si $a = 0$ : **centre d'inertie sur l'axe**.

## Équilibrage dynamique ([[Théorème II - moment cinétique]])

Dans les axes $\mathbf e_1, \mathbf e_2, \mathbf e_3$, avec $J_{12} = \int x_1x_2\,dm$ et $J_{13} = \int x_1x_3\,dm$ :

$$\mathbf J_O = \begin{pmatrix}J_{11} & -J_{12} & -J_{13}\\ -J_{12} & J_{22} & -J_{23}\\ -J_{13} & -J_{23} & J_{33}\end{pmatrix}, \qquad \mathbf H_O = J_{11}\dot\theta\,\mathbf e_1 - J_{12}\dot\theta\,\mathbf e_2 - J_{13}\dot\theta\,\mathbf e_3$$

On dérive avec la formule de [[Vecteur de Poisson|Poisson]] ($\dot{\mathbf e}_2 = \dot\theta\,\mathbf e_3$, $\dot{\mathbf e}_3 = -\dot\theta\,\mathbf e_2$) et on projette $\dot{\mathbf H}_O = a\,\mathbf e_2\wedge m\mathbf g + C_M\mathbf e_1 + C_R^2\mathbf e_2 + C_R^3\mathbf e_3$ :

$$\begin{cases}C_M = J_{11}\ddot\theta - ma\,\mathbf g\cdot\mathbf e_3\\ C_R^2 = J_{13}\dot\theta^2 - J_{12}\ddot\theta\\ C_R^3 = -J_{12}\dot\theta^2 - J_{13}\ddot\theta + ma\,\mathbf g\cdot\mathbf e_1\end{cases}$$

Les couples parasites disparaissent si $J_{12} = J_{13} = 0$ : **l'axe de rotation est principal d'inertie**.

Un rotor peut être équilibré statiquement sans l'être dynamiquement : deux masses égales, opposées par rapport à l'axe mais décalées le long de celui-ci.

## Équilibrer une roue de voiture

On ajoute deux masselottes : $\mu_1$ en $(x_1, y_1, z_1)$ et $\mu_2$ en $(x_2, y_2, z_2)$, sur les deux bords de la jante.

$$\text{statique :}\ \begin{cases}ma + \mu_1y_1 + \mu_2y_2 = 0\\ \mu_1z_1 + \mu_2z_2 = 0\end{cases} \qquad \text{dynamique :}\ \begin{cases}J_{12} + \mu_1x_1y_1 + \mu_2x_2y_2 = 0\\ J_{13} + \mu_1x_1z_1 + \mu_2x_2z_2 = 0\end{cases}$$

Avec les positions imposées par la jante ($x_1 = -\ell_1$, $x_2 = \ell_2$, $y_i^2 + z_i^2 = r_i^2$), la solution est unique.

Exercice d'examen : janvier 2023, Q1.ii (rotor à quatre masses), résolu dans [[Algo - Centre et tenseur d'inertie]]. Voir aussi [[Centre d'inertie]] et [[Tenseur d'inertie]].
