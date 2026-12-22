# Mouvement d'Euler-Poinsot

> **Chapitre 6** · Livre § 6.2.3, p. 284 · Slides [[Slides_9_2020.pdf#page=8|9 (2020), p. 8-13]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=193|syllabus p. 193]] · [[Chapitre 6 - Mouvement des solides dans l'espace|retour au chapitre]]

## Définitions

- **Mouvement de Poinsot** : mouvement d'un solide autour d'un de ses points fixes, par rapport auquel le moment des forces extérieures est nul.
- **Mouvement d'Euler-Poinsot** : mouvement d'un solide autour de son centre d'inertie, soumis à des forces appliquées uniquement en ce point (comme le poids). Donc $\mathbf M_C = \mathbf 0$.

## Intégrales premières

$\mathbf M_C = \mathbf 0$ donne $\mathbf H_C = \text{cte}$ ([[Théorème II - moment cinétique]]), et la puissance en $C$ est nulle, donc $T_C = \text{cte}$. On en tire :

$$\boldsymbol\omega\cdot\mathbf H_C = 2T_C = \text{cte}$$

La projection de $\boldsymbol\omega$ sur la direction fixe de $\mathbf H_C$ est constante.

## Cônes de Poinsot

- Dans l'espace, $\boldsymbol\omega$ décrit un cône d'axe $\mathbf H_C$ : le **cône d'herpolhodie** (fixe).
- Dans le solide, $\boldsymbol\omega$ décrit le **cône de polhodie** (lié au solide).
- Le cône de polhodie roule sans glisser sur le cône d'herpolhodie. Leur génératrice commune est portée par $\boldsymbol\omega$.

Pour un **solide de révolution**, les équations d'Euler montrent que le spin $\omega_3 = n$ est constant. Les deux cônes sont alors à base circulaire, et l'axe du solide tourne à vitesse constante autour de $\mathbf H_C$ : c'est un mouvement de **précession uniforme**. Il n'y a pas de précession si $\boldsymbol\omega\parallel\mathbf H_C$.

Avec $\mathbf k = \mathbf H_C/\Vert\mathbf H_C\Vert$ (direction invariable), $\omega_0 = \Vert\boldsymbol\omega\Vert$ et $H_0 = \Vert\mathbf H_C\Vert$, les trois angles sont constants :

$$\cos\alpha = \frac{\mathbf H_C\cdot\mathbf e_3}{H_0} = \frac{J_3n}{H_0}, \qquad \cos\beta = \frac{\boldsymbol\omega\cdot\mathbf e_3}{\omega_0} = \frac n{\omega_0}, \qquad \cos\gamma = \frac{\boldsymbol\omega\cdot\mathbf H_C}{\omega_0H_0} = \frac{2T_C}{\omega_0H_0}$$

La vitesse de précession $\omega_p$ vient de $\dot{\mathbf e}_3 = \boldsymbol\omega\wedge\mathbf e_3 = \omega_p\,\mathbf k\wedge\mathbf e_3$, en norme : $\omega_p = \dfrac{\omega_0\sin\beta}{\sin\alpha}$.

**Cas général** (solide quelconque avec $\mathbf M_C = \mathbf 0$) : le mouvement est un roulement sans glissement de l'**ellipsoïde d'inertie** sur le **plan invariant**, perpendiculaire à $\mathbf H_C$.

## Équilibre de rotation

On cherche $\boldsymbol\omega$ constant : $\dot\omega_1 = \dot\omega_2 = \dot\omega_3 = 0$. Les [[Équations d'Euler]] avec $\mathbf M_C = \mathbf 0$ deviennent

$$(J_3 - J_2)\omega_2\omega_3 = 0, \quad (J_1 - J_3)\omega_1\omega_3 = 0, \quad (J_2 - J_1)\omega_1\omega_2 = 0$$

Pour des moments distincts, au moins deux $\omega_i$ sont nuls : $\omega_1 = \omega_2 = 0$, $\omega_3 = n$. **L'équilibre de rotation est une rotation autour d'un axe principal d'inertie.**

## Stabilité

Méthode des petites perturbations (voir [[Équilibre et stabilité]]) : $\omega_1 = \eta_1$, $\omega_2 = \eta_2$, $\omega_3 = n + \eta_3$. On linéarise ($\eta_i$ petits) :

$$\begin{cases}J_1\dot\eta_1 + (J_3 - J_2)\,n\,\eta_2 = 0\\ J_2\dot\eta_2 + (J_1 - J_3)\,n\,\eta_1 = 0\\ J_3\dot\eta_3 = 0\end{cases}$$

Donc $\eta_3$ est constant. On dérive la première et on y injecte $\dot\eta_2$ :

$$\ddot\eta_{1,2} + \Omega^2\,\eta_{1,2} = 0, \qquad \Omega^2 = \frac{(J_3 - J_2)(J_3 - J_1)}{J_1J_2}\,n^2$$

| Signe | Solution | Conclusion |
| --- | --- | --- |
| $\Omega^2 > 0$ | sinus et cosinus, perturbation bornée | **stable** (marginalement) |
| $\Omega^2 < 0$ | exponentielles, perturbation qui croît | **instable** |

$\Omega^2 > 0$ quand $J_3$ est le **plus grand** ou le **plus petit** des trois moments. La rotation autour de l'axe **intermédiaire** est instable. Un solide de révolution tourne toujours de façon stable autour de son axe.

C'est une démonstration demandée à l'examen (voir [[Questions de théorie]]).
