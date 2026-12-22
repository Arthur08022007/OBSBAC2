# Grandeurs résultantes

> **Chapitre 2** · Livre § 2.1, p. 57 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=45|syllabus p. 45]] · [[Chapitre 2 - Système de points matériels|retour au chapitre]]

Pour un système de $N$ points (ou un milieu continu, en remplaçant $m_i$ par $dm$ et la somme par une intégrale), on résume le mouvement et les forces par quelques grandeurs globales. L'indice indique l'origine des axes utilisés.

## Grandeurs cinématiques

| Grandeur | Expression | Dimension |
| --- | --- | --- |
| Masse totale | $m = \sum m_i$ | $M$ |
| Moment statique | $\mathbf Q_O = \sum m_i\,\mathbf s_i = m\,\mathbf c$ | $ML$ |
| Quantité de mouvement | $\mathbf N_O = \sum m_i\,\dot{\mathbf s}_i = m\,\dot{\mathbf c}$ | $MLT^{-1}$ |
| Moment cinétique | $\mathbf H_O = \sum m_i\,\mathbf s_i\wedge\dot{\mathbf s}_i$ | $ML^2T^{-1}$ |
| Énergie cinétique | $T_O = \frac12\sum m_i\,\Vert\dot{\mathbf s}_i\Vert^2$ | $ML^2T^{-2}$ |

Le moment statique définit le **centre d'inertie** $C$ par $\mathbf Q_O = m\,\mathbf c$ (voir [[Centre d'inertie]]).

Ne pas confondre $\mathbf N_O$ (quantité de mouvement) et $N$ (réaction normale), ni $T_O$ (énergie cinétique, toujours avec un indice) et $T$ (période, ou composante tangentielle d'une réaction).

## Grandeurs dynamiques

Si $\mathbf F_i$ est la force appliquée au point $i$ :

| Grandeur | Expression |
| --- | --- |
| Résultante des forces | $\mathbf G = \sum\mathbf F_i$ |
| Moment résultant | $\mathbf M_O = \sum\mathbf s_i\wedge\mathbf F_i$ |
| Puissance totale | $\mathcal P_O = \sum\dot{\mathbf s}_i\cdot\mathbf F_i$ |

Attention à l'ordre dans le moment : **position ∧ force**.

## Ce qu'on en fait

Les trois théorèmes généraux relient chaque grandeur cinématique à la grandeur dynamique correspondante :

- $\dot{\mathbf N}_O = \mathbf G$ : [[Théorème I - quantité de mouvement]]
- $\dot{\mathbf H}_O = \mathbf M_O$ : [[Théorème II - moment cinétique]]
- $\dot T_O = \mathcal P_O$ : [[Théorème III - énergie cinétique]]

Le [[Théorème C]] dit comment calculer ces grandeurs en séparant le mouvement du centre d'inertie et le mouvement autour de lui. Pour un solide, $\mathbf H_C$ et $T_C$ s'écrivent avec le [[Tenseur d'inertie]].
