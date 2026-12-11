# Diagrammes de phases du corps pur

## Chauffage de l'eau à pression constante

En chauffant de l'eau à $P$ constante (évolution réversible), on passe par :

1. **liquide comprimé** (ou sous-refroidi) : $T < T_{sat}(P)$ ;
2. **liquide saturé** : début de l'ébullition ;
3. **mélange liquide-vapeur saturés** : $T$ reste égale à $T_{sat}$ tant qu'il reste du liquide, le volume spécifique $v$ augmente ;
4. **vapeur saturée** : dernière goutte vaporisée ;
5. **vapeur surchauffée** : $T > T_{sat}(P)$.

Toute substance pure se comporte de la même façon.

## Température et pression de saturation

L'ébullition a lieu quand la **pression de saturation** (tension de vapeur) égale la pression extérieure : $P_{sat}(T) = P_{ext}$. Sous 101,325 kPa, l'eau bout à 100 °C ; sous 500 kPa, à 151,8 °C. La fusion a aussi une température qui dépend (peu) de $P$.

Pour l'équilibre $\ell \rightleftharpoons g$, $K_P = P_{sat}$, d'où

$$P_{sat}(T) = \exp\left(-\frac{\Delta_{vap}G^\circ}{RT}\right) = \exp\left(\frac{\Delta_{vap}S^\circ}{R}\right)\exp\left(-\frac{\Delta_{vap}H^\circ}{RT}\right)$$

$P_{sat}$ croît très vite avec $T$ (voir [[Équation de Clapeyron]]).

## Diagramme T-v

- En reliant les états de liquide saturé et de vapeur saturée obtenus à différentes pressions, on obtient la **courbe de saturation** en cloche.
- Sous la cloche : mélange liquide + vapeur, $v = 1 + 2 - 2 = 1$ ; les isobares y sont **horizontales**.
- À gauche : liquide comprimé ; à droite : vapeur surchauffée ($v = 2$).
- Le sommet est le **point critique** : au-delà, plus de distinction entre liquide et gaz (fluide **supercritique**). Pour l'eau, environ 374 °C et 22 MPa.
- Application : le séchage supercritique (aérogels) évite l'interface liquide-gaz ; le circuit primaire d'une centrale nucléaire (15,5 MPa, 330 °C, alors que $T_{sat} = 345\,°C$) est du **liquide comprimé**.

## Diagramme P-v

Même cloche ; ce sont les **isothermes** qui sont horizontales sous la cloche. Exemple : pour l'eau, $T_{sat} = 150\,°C \Leftrightarrow P_{sat} = 476{,}2$ kPa.

## Diagramme P-T

Projection sur le plan P-T : les régions monophasées ($v = 2$) sont séparées par trois courbes ($v = 1$) :

- **sublimation** (S-V), sous le point triple ;
- **fusion** (S-L), presque verticale ;
- **vaporisation** (L-V), du point triple au point critique.

Elles se rejoignent au **point triple** ($v = 0$ ; eau : 0,01 °C, 0,61 kPa). La pente de chaque courbe est donnée par l'[[Équation de Clapeyron]]. Pour l'eau, la courbe de fusion penche vers la **gauche** (pente négative), car la glace est moins dense que le liquide ; pour le CO₂ et la plupart des corps, elle penche vers la droite. Sous la pression du point triple, le solide se sublime sans fondre (CO₂ à 1 atm).

## Lecture des tables

Les propriétés $v$, $u$, $h$, $s$ de l'eau saturée et surchauffée sont tabulées (annexe II-(e) du syllabus). Dans la zone de mélange, avec le titre en vapeur $x$ : $v = v_\ell + x(v_g - v_\ell)$, et de même pour $u$, $h$, $s$.
