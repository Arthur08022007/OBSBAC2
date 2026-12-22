# Trièdre de Frenet

> **Chapitre 1** · Livre § 1.8.2 · Slides [[Lesson_1.pdf#page=5|Lesson 1, p. 5]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=10|syllabus p. 10]] · [[Chapitre 1 - Dynamique du point matériel|retour au chapitre]]

Base locale attachée à la trajectoire $\mathbf s = \mathbf s(\lambda)$, où $\lambda$ est l'**abscisse curviligne** mesurée le long de la courbe.

| Vecteur | Définition | Rôle |
| --- | --- | --- |
| Tangente $\boldsymbol\tau$ | $\boldsymbol\tau = \dfrac{d\mathbf s}{d\lambda}$ (unitaire) | direction de la vitesse |
| Normale principale $\boldsymbol\nu$ | $\boldsymbol\nu = \rho\,\dfrac{d\boldsymbol\tau}{d\lambda}$, avec $\dfrac1\rho = \left\Vert\dfrac{d\boldsymbol\tau}{d\lambda}\right\Vert$ | vers le centre de courbure |
| Binormale $\boldsymbol\beta$ | $\boldsymbol\beta = \boldsymbol\tau\wedge\boldsymbol\nu$ | perpendiculaire au plan osculateur |

$\rho$ est le **rayon de courbure**.

## Vitesse et accélération

$$\dot{\mathbf s} = \dot\lambda\,\boldsymbol\tau, \qquad \ddot{\mathbf s} = \ddot\lambda\,\boldsymbol\tau + \frac{\dot\lambda^2}{\rho}\,\boldsymbol\nu$$

L'accélération n'a jamais de composante selon la binormale.

## Pourquoi c'est utile

Pour un [[Mouvement guidé]] sur une courbe sans frottement, la réaction n'a que des composantes $R_\nu\,\boldsymbol\nu$ et $R_\beta\,\boldsymbol\beta$. Elle est perpendiculaire à $\boldsymbol\tau$, donc à la vitesse : elle ne travaille pas. C'est ce qui permet d'éliminer les réactions en multipliant Newton par $\dot{\mathbf s}$ (voir [[Intégrales premières]]).
