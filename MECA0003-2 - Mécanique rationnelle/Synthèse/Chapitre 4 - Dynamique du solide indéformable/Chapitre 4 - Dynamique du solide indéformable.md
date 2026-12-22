# Chapitre 4 - Dynamique du solide indéformable

Retour à [[MECA0003-2 - Mécanique rationnelle]] · précédent : [[Chapitre 3 - Analyse du mouvement du point matériel]] · suivant : [[Chapitre 5 - Solides en mouvement plan]]

Les outils pour tout exercice de solide : tenseur d'inertie, théorèmes en $C$, contact.

## Notes

1. [[Cinématique du solide]] : milieu continu, $\dot{\mathbf s} = \dot{\mathbf c} + \boldsymbol\omega\wedge\boldsymbol\sigma$
2. [[Centre d'inertie]] : symétries, superposition, Guldin
3. [[Théorème C]] : passage de $O$ à $C$
4. [[Tenseur d'inertie]] : API, transport, tenseurs usuels
5. [[Théorèmes généraux du solide]] : 6 équations indépendantes, point fixe, cohésion
6. [[Contact entre deux solides et liaisons]] : $\mathbf v_{21}$, $\mathbf G_{12}$, puissance, pivot, glissière, rotule

## Les idées à retenir

- 6 ddl : $\mathbf c(t)$ et $\boldsymbol\omega(t)$, avec $\dot{\mathbf s} = \dot{\mathbf c} + \boldsymbol\omega\wedge\boldsymbol\sigma$.
- $m\ddot{\mathbf c} = \mathbf G^{ext}$ et $\dot{\mathbf H}_C = \mathbf M_C^{ext}$ avec $\mathbf H_C = \mathbf J_C\cdot\boldsymbol\omega$ : 6 équations, tout le reste en découle.
- Transport : $\mathbf J_O = m\left(\Vert\mathbf c\Vert^2\mathbf I - \mathbf c\mathbf c\right) + \mathbf J_C$, toujours depuis $C$.
- Produits d'inertie $J_{xy} = +\int xy\,dm$ : ils entrent dans la matrice avec un signe moins.
- Au contact : $\mathbf v_{21} = \mathbf 0$ (réaction inconnue, $\vert T\vert\le\mu_s\vert N\vert$) **ou** $\mathbf v_{21}\neq\mathbf 0$ (loi de Coulomb).

## S'entraîner

- [[Algo - Centre et tenseur d'inertie]]
- [[Exercice type examen - Centre et tenseur d'inertie]]

## Où relire

| Note | Livre 2025 | Slides | Syllabus |
| --- | --- | --- | --- |
| [[Cinématique du solide]] | § 4.1 et 4.2, p. 193 | [[Slides_7_2020.pdf#page=4\|7 (2020), p. 4]] | [[Syllabus_Mecanique_rationnelle-1.pdf#page=112\|p. 112]] |
| [[Centre d'inertie]] | § 4.3 | — | [[Syllabus_Mecanique_rationnelle-1.pdf#page=113\|p. 113]] |
| [[Théorème C]] | § 4.4, p. 202 | [[Slides_7_2020.pdf#page=2\|7 (2020), p. 2-3]] | [[Syllabus_Mecanique_rationnelle-1.pdf#page=113\|p. 113]] |
| [[Tenseur d'inertie]] | § 4.5, p. 204 | [[Slides_7_2020.pdf#page=3\|7 (2020), p. 3]] | [[Syllabus_Mecanique_rationnelle-1.pdf#page=113\|p. 113]] |
| [[Théorèmes généraux du solide]] | § 4.7 à 4.10, p. 215 | [[Slides_7_2020.pdf#page=4\|7 (2020), p. 4-6]] | [[Syllabus_Mecanique_rationnelle-1.pdf#page=114\|p. 114]] |
| [[Contact entre deux solides et liaisons]] | § 4.11, p. 220 | [[Slides_7_2020.pdf#page=7\|7 (2020), p. 7-14]] | [[Syllabus_Mecanique_rationnelle-1.pdf#page=115\|p. 115]] |
