# Sollicitations composées

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Cisaillement et centre de torsion]] · suivant : [[Calcul de flèches]]

En pratique, une section subit plusieurs efforts à la fois. Les contraintes se **superposent** (domaine élastique, petites déformations).

## Tableau de synthèse (à savoir refaire)

| | Traction | Flexion | Torsion | Cisaillement |
| --- | --- | --- | --- | --- |
| Effort | $N$ | $M_y$, $M_z$ | $M_t$ | $T_y$, $T_z$ |
| Contrainte | $\sigma = \dfrac NA$ | $\sigma = -\dfrac{M_z y}{I_z} + \dfrac{M_y z}{I_y}$ | $\tau$ ([[Torsion\|tableau]]) | $\tau = \dfrac{TS_n}{eI}$ |
| Déformation | $\varepsilon = \dfrac{N}{EA}$ | $\chi = \dfrac{M}{EI}$ | $\theta = \dfrac{M_t}{GI_t}$ | $\gamma_m = \dfrac{T}{GA'}$ |
| Rigidité | $EA$ | $EI$ | $C = GI_t$ | $GA'$ |

## Superposition

$$\sigma_{tot} = \sigma_N + \sigma_{M_y} + \sigma_{M_z} \qquad \tau_{tot} = \tau_{T_y} + \tau_{T_z} + \tau_{M_t}$$

puis [[Critères de résistance|von Mises]] : $\sigma_{VM} = \sqrt{\sigma_{tot}^2 + 3\tau_{tot}^2} \le R_e$.

> [!warning] Les règles de réduction des efforts
> - Les **moments de flexion** se calculent par rapport au **centre de gravité**.
> - Le **moment de torsion** se calcule par rapport au **centre de torsion**.
> - Additionner les contraintes **avec leur signe** : traction ou compression pour les $\sigma$, sens du flux pour les $\tau$. Deux $\tau$ s'ajoutent sur une paroi et se retranchent sur l'autre.

## Effort normal excentré

Si $P$ (compression) est appliqué en $(e_y, e_z)$ par rapport au CG : $M_y = Pe_z$ et $M_z = Pe_y$, d'où

$$\sigma = -P\left(\frac1A + \frac{e_z z}{I_y} + \frac{e_y y}{I_z}\right)$$

## Noyau central

> Région de la section où l'on peut appliquer une force de **compression** sans créer de **traction** nulle part.

Important pour les matériaux qui ne résistent pas à la traction (maçonnerie, béton non armé). Condition : $\sigma = \dfrac NA + \dfrac{M y}{I} \ge 0$ partout.

Rectangle $b \times h$ : **losange** de diagonales $b/3$ et $h/3$ (« **règle du tiers central** » : excentricité $|e| \le h/6$ selon $h$, $|e| \le b/6$ selon $b$). Disque de rayon $R$ : disque de rayon $R/4$.

## Méthode (TP11-12, typique d'une question d'examen)

1. Réduire les charges **à la section demandée** (souvent l'encastrement) : $N$, $T_y$, $T_z$, $M_y$, $M_z$, $M_t$. Attention aux bras de levier dans l'espace (tube coudé, plaque d'extrémité).
2. Caractéristiques de la section : $A$, $I_y$, $I_z$, CT, $I_t$, ainsi que $S_n$ aux points demandés. Pour un profilé du catalogue, attention au **changement de repère** (axe fort, axe faible).
3. Pour chaque point (1, 2, 3…) : $\sigma_N$, $\sigma_{M_y}$, $\sigma_{M_z}$, $\tau_T$, $\tau_{M_t}$ avec leur signe, à vérifier physiquement (quelle fibre est tendue ?).
4. Mettre les résultats **dans un tableau** (demandé à l'examen).
5. $\sigma_{VM}$ en chaque point, comparé à $R_e$.
6. Si c'est demandé, dessiner qualitativement les $\tau$ de torsion (flux circulant) et de cisaillement (flux + diagramme).

## Exemples résolus

- [[TP11_soll.combinées.pdf]] : ex. 82 ; examen 2010-2011 S2 Q2 (tube coudé rectangulaire, points 1-2-3) ; examen 2007-2008 S1 Q2 (colonne HE 320 B, $P$ et $Q$ excentrés).
- [[TP12_soll_combinees.pdf]] : ex. 257.

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=53|Cahier de TP p. 53-56]]
- [[2019 - Synthèse.pdf#page=21|Synthèse 2019 p. 21]] et p. 30 (tableau), p. 33 (noyau central)
