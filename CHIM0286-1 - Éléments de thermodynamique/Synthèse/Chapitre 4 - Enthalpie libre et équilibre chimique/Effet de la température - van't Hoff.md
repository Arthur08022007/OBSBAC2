# Effet de la température - van't Hoff

## Équation de van't Hoff

En dérivant $\ln K = -\Delta_rG^\circ/RT$ par rapport à $T$ et en utilisant $\left(\partial(G/T)/\partial T\right)_P = -H/T^2$ (Gibbs-Helmholtz ; démonstration p. 100-101 du syllabus) :

$$\boxed{\frac{d\ln K}{dT} = \frac{\Delta_rH^\circ}{RT^2}} \qquad\Longleftrightarrow\qquad \frac{d\ln K}{d(1/T)} = -\frac{\Delta_rH^\circ}{R}$$

Graphiquement, $\ln K$ en fonction de $1/T$ est une **droite** de pente $-\Delta_rH^\circ/R$ (sur un intervalle de $T$ assez petit). C'est une méthode **non calorimétrique** de mesure des enthalpies de réaction.

## Forme intégrée

Si $\Delta_rH^\circ$ est constant sur l'intervalle :

$$\ln\frac{K_2}{K_1} = \frac{\Delta_rH^\circ}{R}\,\frac{T_2 - T_1}{T_1T_2} = -\frac{\Delta_rH^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)$$

## Interprétation

| Réaction | Quand $T$ augmente |
| :-- | :-- |
| endothermique, $\Delta_rH^\circ > 0$ | $K$ augmente : l'équilibre se déplace vers les produits |
| exothermique, $\Delta_rH^\circ < 0$ | $K$ diminue : l'équilibre se déplace vers les réactifs |
| athermique, $\Delta_rH^\circ = 0$ | $K$ ne dépend pas de $T$ |

C'est la forme quantitative du principe de Le Chatelier pour la température.

## Exemple : synthèse de l'ammoniac

$\text{N}_2 + 3\text{H}_2 \rightleftharpoons 2\text{NH}_3$, $K_P = \dfrac{p_{\text{NH}_3}^2}{p_{\text{N}_2}\,p_{\text{H}_2}^3}$ ($p_i$ en atm).

$\Delta_rH^\circ = 2\,\Delta_fH^\circ(\text{NH}_3) = 2\times(-46) = -92$ kJ : la réaction est exothermique, $K$ diminue quand $T$ augmente.

## Pièges

- $K$ et $\Delta_rH^\circ$ doivent se rapporter à la **même écriture** de la réaction.
- Températures en kelvins, $\Delta_rH^\circ$ en J mol⁻¹.
- La même équation, appliquée à l'équilibre liquide-vapeur, donne la relation de Clausius-Clapeyron (voir [[Équation de Clapeyron]]).
