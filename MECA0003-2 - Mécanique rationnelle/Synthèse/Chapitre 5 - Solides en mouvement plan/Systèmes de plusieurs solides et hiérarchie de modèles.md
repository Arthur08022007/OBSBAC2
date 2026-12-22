# Systèmes de plusieurs solides et hiérarchie de modèles

> **Chapitre 5** · Livre § 5.4 et 5.5, p. 259 et 269 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=138|syllabus p. 138]] · [[Chapitre 5 - Solides en mouvement plan|retour au chapitre]]

## Choisir le système

| On cherche… | On étudie… | Pourquoi |
| --- | --- | --- |
| le mouvement | l'**ensemble** | les forces intérieures disparaissent de I et II, et de III si les liaisons sont parfaites |
| une réaction entre deux solides | **un seul** solide | cette réaction devient extérieure |

1. Compter les ddl : somme des ddl de chaque solide moins les liaisons.
2. Vérifier si une composante de $\mathbf N_O$ est conservée : aucune force extérieure dans cette direction.
3. Écrire $T_O$ comme la **somme** des énergies cinétiques de chaque solide, avec les vitesses **absolues** de leurs centres d'inertie.
4. Isoler ensuite un solide pour obtenir les réactions et vérifier les hypothèses (contact, adhérence).

L'énergie totale ne donne qu'**une** équation : elle ne suffit pas s'il y a 2 ddl.

## Exemple : disque sur un prisme mobile

Un disque plein de masse $m$ roule sans glisser sur un prisme de masse $M$ et d'angle $\alpha$, posé sur un sol lisse.

- Aucune force extérieure horizontale : la quantité de mouvement horizontale du système est conservée.
- Contact sans glissement et sol lisse : l'énergie du système est conservée. Celle du disque seul **ne l'est pas**.
- On isole le disque pour trouver $N$ et $T$. L'adhérence demande

$$\mu_s\ge\frac{M + m}{3M + m}\tan\alpha$$

Vérification : pour $M\to\infty$, on retrouve $\frac13\tan\alpha$, le résultat du plan incliné fixe ([[Roulement sans glissement]]).

Méthode détaillée : [[Algo - Système de plusieurs solides]].

## Hiérarchie de modèles

Un modèle se choisit selon le phénomène à expliquer. On commence par le plus simple, puis on ajoute un effet à la fois :

| Modèle | Ce qu'il ajoute |
| --- | --- |
| Point matériel qui glisse sans frottement | référence |
| Solide qui roule sans glisser | l'énergie de rotation, qui ralentit la descente d'un facteur $1 + J_C/(ma^2)$ |
| Roulement avec glissement | la dissipation par frottement |
| Plusieurs solides reliés | les mouvements relatifs |

## Exemple : suspension d'un véhicule

**Modèle à 1 ddl.** Une masse $m$ de cote $z$ est reliée à la route, de cote $y(t)$, par un ressort (raideur $k$, longueur naturelle $\ell$) et un amortisseur $c$ :

$$m\ddot z = -k(z - y - \ell) - c(\dot z - \dot y) - mg$$

Avec $z_0 = \ell - mg/k$ (équilibre sur route plane), $\delta = z - z_0$, $\omega_0^2 = k/m$ et $2\zeta\omega_0 = c/m$ :

$$\ddot\delta + 2\zeta\omega_0\,\dot\delta + \omega_0^2\,\delta = 2\zeta\omega_0\,\dot y + \omega_0^2\,y$$

C'est un [[Oscillateurs|oscillateur]] amorti forcé par la route. Une route ondulée $y = Y\sin(2\pi x/L)$ parcourue à vitesse $v$ excite à la pulsation $2\pi v/L$ : il existe une vitesse critique de résonance.

**Modèle à 2 ddl.** On ajoute la masse de la roue, reliée à la route par la raideur du pneu. On obtient deux oscillateurs couplés, avec deux pulsations propres.
