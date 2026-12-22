# Calcul de flèches

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Sollicitations composées]] · suivant : [[Second ordre et flambement]]

Il s'agit maintenant de calculer les **déplacements** et non plus les contraintes. Déplacements ($\Delta L$, $v$, $\varphi$, $\psi$) et déformations ($\varepsilon$, $\chi$, $\theta$, $\gamma$) sont deux choses différentes.

On ne garde que la **flexion**. On néglige l'allongement dû à $N$ et la déformation due à $T$, sauf si l'énoncé les demande.

## Équation de l'élastique

$$\chi = \frac{M}{EI} = -\frac{d^2v}{dx^2} \qquad\Longrightarrow\qquad \frac{d^2v}{dx^2} = -\frac{M(x)}{EI}$$

On intègre deux fois. Les **2 constantes** se fixent par les conditions d'appui : encastrement $v = 0$, $v' = 0$ ; appui $v = 0$ ; symétrie $v' = 0$.

Exemple : console de longueur $L$ avec $P$ en bout ($M = -Px$) : $v(0) = \dfrac{PL^3}{3EI}$, $\varphi(0) = \dfrac{PL^2}{2EI}$.

## Cas de base (formules p. 255-256 du livre, à connaître)

**Console (encastrée en B, libre en A, longueur $L$)**

| Charge | Rotation $\varphi_A$ | Flèche $f_A$ |
| --- | --- | --- |
| Couple $M$ en A | $\dfrac{ML}{EI}$ | $\dfrac{ML^2}{2EI}$ |
| Force $P$ en A | $\dfrac{PL^2}{2EI}$ | $\dfrac{PL^3}{3EI}$ |
| Uniforme $p$ | $\dfrac{pL^3}{6EI}$ | $\dfrac{pL^4}{8EI}$ |
| Triangle (charge totale $P$, maximum à l'encastrement) | $\dfrac{PL^2}{12EI}$ | $\dfrac{PL^3}{15EI}$ |

**Poutre bi-appuyée (portée $L$)**

| Charge | $M_{max}$ | Rotations | Flèche |
| --- | --- | --- | --- |
| Couple $M$ en B | $M$ | $\varphi_A = \dfrac{ML}{6EI}$, $\varphi_B = -\dfrac{ML}{3EI}$ | $\dfrac{ML^2}{16EI}$ au milieu ; max $\dfrac{ML^2}{15{,}588\,EI}$ en $x = L/\sqrt3$ |
| $P$ au milieu | $\dfrac{PL}{4}$ | $\pm\dfrac{PL^2}{16EI}$ | $\dfrac{PL^3}{48EI}$ |
| Uniforme $p$ | $\dfrac{pL^2}{8}$ | $\pm\dfrac{pL^3}{24EI}$ | $\dfrac{5pL^4}{384EI}$ |
| Triangle (charge totale $P$) | $\dfrac{2PL}{9\sqrt3}$ | $\varphi_A = \dfrac{7PL^2}{180EI}$, $\varphi_B = -\dfrac{8PL^2}{180EI}$ | $0{,}0130\dfrac{PL^3}{EI}$ en $x = 0{,}5191L$ |

Les signes dépendent du sens de la charge. Le plus sûr : **dessiner la déformée** et donner le sens de chaque déplacement avec une flèche (↓, →).

## Méthode de décomposition (structures)

1. Tracer (ou relire) le **diagramme des moments** : il guide la décomposition.
2. Découper la structure en **tronçons rectilignes**, chacun ramené à un **cas de base** qui a le même diagramme de $M$ et les mêmes liaisons.
3. **Partir d'un point fixe** (encastrement) et avancer. Pour chaque tronçon, considérer les tronçons **suivants comme rigides** (indéformables), et transporter les efforts du bout libre jusqu'à l'extrémité du tronçon (une force excentrée donne un force + un couple).
4. Chaque tronçon donne, à son extrémité, une flèche $f_i$ et une rotation $\varphi_i$. La rotation fait **pivoter tout ce qui suit comme un corps rigide** : déplacement $\varphi_i \times$ (bras de levier).
5. **Sommer** toutes les contributions au point demandé : $v_D = \sum (f_i + \varphi_i\,d_i)$ et $\varphi_D = \sum\varphi_i$.

> [!tip] Une rotation $\varphi$ d'un tronçon vertical donne un déplacement **horizontal** $\varphi h$ au sommet. La « flèche » du tableau est perpendiculaire au tronçon, ce qui n'est pas forcément la verticale (TP13 : le déplacement est horizontal).

**Torsion** : un tronçon tordu de $\psi = M_tL/(GI_t)$ fait tourner ce qui suit. Un point à une distance $d$ de son axe se déplace de $\psi d$.

**Annuler un déplacement** (examen 2011-2012 S2 Q1) : écrire $v_A(P) + v_A(M) = 0$ et résoudre pour $M$.

## Exemples résolus

- [[TP13_Flèches_(ex_104_182_211).pdf]] : ex. 104, 182 et 211 (poutre ABC, charge $P$ en B).
- [[TP14_Flèche.pdf]] : examen 2011-2012 S2 Q1 (console ABC, $M$ tel que $v_A = 0$) et examen 2012-2013 S2 Q2 (poutre ABCD, flèche et rotation en D).
- 7 exercices supplémentaires **avec solutions numériques** dans le [[Cahier de TP - 15 seances.pdf#page=62|cahier, p. 62-63]] ($EI = 1{,}75\cdot10^4$ kN·m²).

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=57|Cahier de TP p. 57-63]] (tableaux p. 60)
- [[2019 - Synthèse.pdf#page=7|Synthèse 2019 p. 7-9]] (exemple complet, torsion p. 9)
- [[MECA0001-2 - Mécanique des matériaux/support de cours/synthèses/2021 - Synthèse.pdf|Synthèse 2021]], § 8
