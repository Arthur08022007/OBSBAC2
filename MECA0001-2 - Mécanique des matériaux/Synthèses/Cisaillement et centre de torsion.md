# Cisaillement et centre de torsion

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Torsion]] · suivant : [[Sollicitations composées]]

L'effort tranchant $T$ (qui accompagne toujours un moment variable, puisque $T = dM/dx$) crée des contraintes **tangentielles** $\tau$. $T_y$ est lié à $M_z$, et $T_z$ à $M_y$.

## Effort rasant

Deux poutres posées l'une sur l'autre **glissent** à l'interface. Une fois **solidarisées** (goujons, colle), elles travaillent comme un seul bloc, et les connecteurs reprennent l'**effort rasant**.

Équilibre horizontal de la partie $A_{II}$ d'un tronçon $dx$ :

$$dR = \frac{dM}{I}\int_{A_{II}} y\,dA = \frac{T\,S_n}{I}\,dx$$

## Formule de Jourawski

En paroi mince, $\tau$ est uniforme sur l'épaisseur. Par la réciprocité des contraintes tangentielles ($\tau_{rasant} = \tau_{tranchant}$) :

$$\boxed{\tau = \frac{T\,S_n}{e\,I}}$$

- $S_n$ : **moment statique**, par rapport à l'axe neutre de flexion, de la portion d'aire **coupée** (de l'extrémité libre jusqu'au point étudié). On le calcule comme aire × distance de son CG à l'axe.
- $e$ : épaisseur **au point étudié** (âme $a$ ou semelle $e$).
- $I$ : inertie de **flexion** autour de l'axe **perpendiculaire** à $T$ ($T_y$ va avec $I_z$).

Distributions typiques : rectangle, **parabole** avec $\tau_{max} = \frac32\frac{T}{A}$ ; double-té, $\tau$ quasi constant dans l'âme et linéaire dans les semelles, nul aux bouts des semelles. On approxime souvent par $\tau \approx T/A_{âme}$ ($A' = \frac56 A$ pour un rectangle).

## Exemple : profil en U ($T$ parallèle à l'âme)

- Point B dans la semelle, à $u$ du bout libre : $S_{n,B} = u\,e\,\frac h2$, d'où $\tau_B = \dfrac{T u h}{2I}$ (linéaire en $u$).
- Point C dans l'âme, à $y$ de l'axe neutre : $S_{n,C} = \dfrac{ebh}{2} + \dfrac{ah^2}{8}\left(1 - \left(\dfrac{2y}{h}\right)^2\right)$, d'où $\tau_C = \dfrac{T\,S_{n,C}}{a\,I}$ (parabolique, maximum sur l'axe neutre).

**Tube symétrique** chargé selon son axe de symétrie : $\tau = 0$ sur l'axe de symétrie. On peut donc « fendre » le tube à cet endroit et le traiter comme une section ouverte.

## Centre de torsion (CT)

> Point par lequel doit passer l'effort tranchant pour **ne pas créer de torsion**. Les $\tau$ ne sont alors dues qu'à $T$.

Pour le U : les flux dans les semelles donnent $H = \int\tau\,dA = \dfrac{Teh b^2}{4I}$. Le moment de ces flux est compensé si $T$ passe à une distance $t$ de la ligne moyenne de l'âme, **à l'extérieur** du U :

$$t = \frac{H\,h}{T} = \frac{e\,h^2 b^2}{4I}$$

Où se trouve le CT :
- **deux axes de symétrie** : CT = CG ;
- **un axe de symétrie** : CT sur cet axe, mais distinct du CG. On le calcule comme pour le U ;
- **aucun** axe : deux calculs, un par direction ;
- **parois minces concourantes** en un point (cornière, T) : CT en ce point.

> [!warning] Si la charge ne passe **pas** par le CT, il faut ajouter un moment de torsion $M_t = T \times d$ ($d$ : distance de la ligne d'action au **CT**), puis sommer $\tau_T + \tau_{M_t}$. C'est le cas typique d'un U chargé par son poids propre au CG.

## Méthode

1. $T$ dans la section ([[Diagrammes MNT]]) ; $I$ autour de l'axe perpendiculaire à $T$ ([[Caractéristiques des sections]]).
2. Pour chaque point demandé : découper l'aire « au-delà » du point, en calculer $S_n$, puis $\tau = TS_n/(eI)$.
3. Dessiner le **flux** : il « coule » dans le sens de $T$ dans l'âme et se répartit dans les semelles, en restant continu aux nœuds.
4. Position du CT ; si $T$ ne passe pas par le CT, ajouter la [[Torsion]].

## Exemples résolus

- [[TP10_cisaillement.pdf]] : ex. 114 (trois planches collées, effort rasant), ex. 37 (distribution des $\tau$ en paroi mince), ex. 192 (charge hors CT : cisaillement + torsion).

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=45|Cahier de TP p. 45-52]]
- [[2019 - Synthèse.pdf#page=17|Synthèse 2019 p. 17-21]]
- [[MECA0001-2 - Mécanique des matériaux/support de cours/synthèses/2021 - Synthèse.pdf|Synthèse 2021]], « Cisaillement »
