# Système à masse variable

> **Chapitre 2** · Livre § 2.6, p. 66 · Interrogation [[MecaNov26_pub.pdf]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=48|syllabus p. 48]] · [[Chapitre 2 - Système de points matériels|retour au chapitre]]

## Équation du mouvement

Pour un système dont la masse varie, $m = m(t)$ (fusée, chaîne qui tombe, goutte qui grossit) :

$$m(t)\,\ddot{\mathbf s} = \mathbf G + \mathbf P, \qquad \mathbf P = \frac{dm}{dt}\,\mathbf w$$

- $\mathbf s$ : position du centre d'inertie du système ;
- $\mathbf G$ : résultante des forces extérieures ;
- $\mathbf P$ : la **poussée** ;
- $\mathbf w$ : vitesse **relative au système** des matières absorbées (juste avant l'absorption) ou éjectées (juste après l'éjection), $\mathbf w = \mathbf v_{\text{matières}} - \mathbf v_{\text{corps}}$.

$\frac{dm}{dt} > 0$ en cas d'absorption, $< 0$ en cas d'éjection. La poussée contient son signe : on ne le corrige pas à la main. Accumuler de la masse au repos a le même effet qu'une force de freinage.

Vitesse absolue des matières : $\mathbf v_a = \dot{\mathbf s} + \mathbf w$ (entraînement + relative).

## Question de théorie : quand peut-on écrire $\frac{d}{dt}(m\dot{\mathbf s}) = \mathbf F$ ?

On a $\dfrac{d}{dt}(m\dot{\mathbf s}) = \mathbf F \Leftrightarrow m\ddot{\mathbf s} = \mathbf F - \dfrac{dm}{dt}\dot{\mathbf s}$.

En comparant avec $m\ddot{\mathbf s} = \mathbf F + \dfrac{dm}{dt}\mathbf w$, les deux ne sont équivalentes que si $\mathbf w = -\dot{\mathbf s}$, c'est-à-dire si les matières absorbées ou éjectées sont **au repos absolu**.

## Démarche d'exercice

1. Trouver la loi de variation de la masse $m(t)$.
2. Écrire l'équation du mouvement avec la poussée.
3. Résoudre, en découpant en phases si la poussée s'arrête (voir [[Méthode - point matériel]]).

Complément classique (hors synthèses) : fusée sans force extérieure qui éjecte ses gaz à la vitesse relative $u$ vers l'arrière ($\mathbf w = -u\,\mathbf e$) : $m\,dv = -u\,dm$, d'où l'équation de Tsiolkovski $\Delta v = u\ln\dfrac{m_0}{m}$.

## Hypothèses et pièges

- Le bilan vient de $\dfrac{d}{dt}(m\dot{\mathbf s}) = \mathbf G + \dfrac{dm}{dt}\,\mathbf v_a$. S'il y a plusieurs flux, on somme les poussées $\dfrac{dm_i}{dt}\,\mathbf w_i$.
- **L'énergie n'est pas conservée.** Les forces internes entre le système principal et les masses absorbées ou éjectées développent une puissance non nulle. Une intégrale première obtenue en multipliant par $\dot{\mathbf s}$ n'exprime donc ni la conservation de l'énergie du système total, ni celle du système à masse variable (interrogation de novembre 2026, [[MecaNov26_pub.pdf]]).
- Une fusée posée au sol ne décolle que si la poussée dépasse son poids ; avant, la réaction du sol compense. À l'extinction, la vitesse est continue mais l'accélération saute.
