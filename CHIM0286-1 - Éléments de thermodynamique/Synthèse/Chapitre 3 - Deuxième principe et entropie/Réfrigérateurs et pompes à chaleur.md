# Réfrigérateurs et pompes à chaleur

Un réfrigérateur et une pompe à chaleur (thermopompe) sont des machines thermiques parcourues **à l'envers** : elles reçoivent un travail $W > 0$, prélèvent une chaleur $Q_c > 0$ à la source froide et rejettent $Q_h < 0$ à la source chaude. Le premier principe sur un cycle donne $W = -(Q_c + Q_h)$. Par l'[[Énoncés du deuxième principe|énoncé de Clausius]], $W = 0$ est impossible.

La seule différence entre les deux est l'**effet désiré**, qui définit le coefficient de performance (COP).

## Réfrigérateur

L'effet désiré est la chaleur **extraite** de la source froide :

$$COP_R = \frac{Q_c}{W} = \frac{Q_c}{-(Q_c + Q_h)} = \frac{1}{-\dfrac{Q_h}{Q_c} - 1}$$

Pour le cycle de Carnot inversé (réfrigérateur réversible), $-Q_h/Q_c = T_h/T_c$ :

$$COP_{R,rév} = \frac{T_c}{T_h - T_c}$$

Le COP peut être **supérieur à 1**. Comparaison :

- $COP_R < COP_{R,rév}$ : réfrigérateur irréversible (réel) ;
- $COP_R = COP_{R,rév}$ : réfrigérateur réversible ;
- $COP_R > COP_{R,rév}$ : impossible.

## Pompe à chaleur

L'effet désiré est la chaleur **rejetée** vers la source chaude (chauffer une maison) :

$$COP_{PAC} = \frac{-Q_h}{W} = \frac{1}{1 + \dfrac{Q_c}{Q_h}}, \qquad COP_{PAC,rév} = \frac{T_h}{T_h - T_c}$$

Toujours $COP_{PAC} = COP_R + 1$ entre les mêmes sources, donc $COP_{PAC} > 1$ : on récupère plus de chaleur qu'on ne fournit de travail.

## Exemple

Un congélateur à $-18\,°C$ (255 K) dans une pièce à $20\,°C$ (293 K) : $COP_{R,rév} = 255/38 \approx 6{,}7$. Une pompe à chaleur entre $0\,°C$ et $20\,°C$ : $COP_{PAC,rév} = 293/20 \approx 14{,}7$. Les valeurs réelles sont bien plus faibles.

## Pièges

- Le COP croît quand l'écart $T_h - T_c$ **diminue** : c'est l'inverse du rendement d'un moteur.
- Les températures sont en kelvins.
