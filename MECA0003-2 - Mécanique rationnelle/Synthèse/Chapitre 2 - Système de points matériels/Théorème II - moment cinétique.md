# Théorème II - moment cinétique

> **Chapitre 2** · Livre § 2.3 · Slides [[Slides_7_2020.pdf#page=5|7 (2020), p. 5]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=46|syllabus p. 46]] · [[Chapitre 2 - Système de points matériels|retour au chapitre]]

## Énoncé

Dans un repère inertiel, la dérivée du moment cinétique par rapport à un **point fixe** $O$ est égale au moment résultant, par rapport à ce point, des forces **extérieures** :

$$\dot{\mathbf H}_O = \mathbf M_O^{\text{ext}}$$

Il renseigne sur la rotation du système autour de $O$.

## Démonstration

$$\dot{\mathbf H}_O = \frac{d}{dt}\sum_i m_i\,\mathbf s_i\wedge\dot{\mathbf s}_i = \sum_i m_i\,\mathbf s_i\wedge\ddot{\mathbf s}_i = \sum_i\mathbf s_i\wedge\mathbf F_i = \mathbf M_O^{\text{ext}}$$

car $\dot{\mathbf s}_i\wedge\dot{\mathbf s}_i = 0$. Les moments des forces intérieures s'annulent deux à deux, puisque ces forces sont portées par la droite qui joint les deux points.

## Au centre d'inertie

Le théorème vaut **sans correction** en $C$, dans des axes parallèles aux axes inertiaux (repère de König) :

$$\dot{\mathbf H}_C = \mathbf M_C^{\text{ext}}$$

Démonstration : avec le [[Théorème C]], $\dot{\mathbf H}_O = m\,\mathbf c\wedge\ddot{\mathbf c} + \dot{\mathbf H}_C = \mathbf c\wedge\mathbf G + \dot{\mathbf H}_C$ et $\mathbf M_O = \mathbf c\wedge\mathbf G + \mathbf M_C$.

**On n'écrit ce théorème qu'en un point fixe ou au centre d'inertie**, jamais en un point quelconque mobile.

## Pour un solide

$\mathbf H_C = \mathbf J_C\cdot\boldsymbol\omega$, et $\mathbf H_O = \mathbf J_O\cdot\boldsymbol\omega$ si $O$ est un point fixe du solide (voir [[Tenseur d'inertie]] et [[Théorèmes généraux du solide]]). Projeté sur les axes principaux d'inertie, le théorème donne les [[Équations d'Euler]].

## Usage

- Point matériel : on l'obtient en multipliant Newton par $\mathbf s\,\wedge$. Pour une [[Force centrale]], $\mathbf s\wedge\mathbf F = 0$, donc $\mathbf s\wedge\dot{\mathbf s} = \mathbf h$ est constant.
- Mouvement plan : on projette sur $\mathbf E_z$, ce qui donne 1 équation.
- Si $\mathbf e\cdot\mathbf M_O = 0$ pour un axe fixe $\mathbf e$ : $\mathbf e\cdot\mathbf H_O$ est constant (voir [[Intégrales premières]] et [[Toupie]]).
