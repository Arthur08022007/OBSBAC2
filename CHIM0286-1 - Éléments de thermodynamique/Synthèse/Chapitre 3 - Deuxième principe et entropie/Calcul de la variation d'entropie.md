# Calcul de la variation d'entropie

**Principe** : $S$ est une fonction d'état. Pour calculer $\Delta S_{syst}$, on intègre $\delta Q_{rév}/T$ le long d'**un chemin réversible quelconque** reliant l'état initial à l'état final, même si la transformation réelle est irréversible.

## Processus particuliers

### 1. Détente isotherme d'un gaz parfait

$\Delta U = 0$, donc $Q_{rév} = -W_{rév} = nRT\ln\frac{V_2}{V_1}$ et

$$\Delta S = nR\ln\frac{V_2}{V_1} = nR\ln\frac{P_1}{P_2}$$

Positif pour une détente. C'est **le même** $\Delta S_{syst}$ pour une détente monotherme irréversible entre les mêmes états.

### 2. Adiabatique réversible

$\delta Q_{rév} = 0$, donc $\Delta S = 0$ : une adiabatique réversible est **isentropique**. Attention, une adiabatique irréversible a $\Delta S > 0$.

### 3. Chauffage ou refroidissement isobare ou isochore

Pas besoin de préciser la réversibilité, car $Q_P = \Delta H$ et $Q_V = \Delta U$ sont des fonctions d'état.

$$\Delta S = \int_{T_1}^{T_2}\frac{nC_P}{T}\,dT \;\overset{C_P\ \text{cste}}{=}\; nC_P\ln\frac{T_2}{T_1} \qquad (\text{isobare})$$

Même chose avec $C_V$ pour un chauffage isochore.

### 4. Changement de phase réversible

À pression donnée, à la température de transition, un changement de phase est réversible et $Q_{rév} = \Delta H$ :

$$\Delta_{trans}S = \frac{\Delta_{trans}H}{T_{trans}}, \qquad \text{ex. } \Delta_{vap}S = \frac{\Delta_{vap}H}{T_{éb}}$$

Fusion, vaporisation et sublimation ont $\Delta S > 0$.

### 5. Mélange de gaz parfaits à $T$ et $P$ constants

Sans interactions, chaque gaz se détend de son volume initial au volume total :

$$\Delta_{mél}S = n_AR\ln\frac{V_A+V_B}{V_A} + n_BR\ln\frac{V_A+V_B}{V_B} = -R\,(n_A\ln x_A + n_B\ln x_B) > 0$$

### 6. Gaz parfait de $(P_1,V_1,T_1)$ à $(P_2,V_2,T_2)$

Chemin en deux étapes réversibles : isotherme à $T_1$ jusqu'à $V_2$, puis isochore jusqu'à $T_2$.

$$\Delta S = nR\ln\frac{V_2}{V_1} + nC_V\ln\frac{T_2}{T_1} = -nR\ln\frac{P_2}{P_1} + nC_P\ln\frac{T_2}{T_1} = nC_P\ln\frac{V_2}{V_1} + nC_V\ln\frac{P_2}{P_1}$$

Valable pour une détente réelle (irréversible) comme réversible.

## Transformation réelle irréversible : méthode

1. Repérer l'état initial et l'état final.
2. Construire un **chemin de transformations réversibles** passant par des états intermédiaires où l'on sait calculer (chauffage, changement de phase à la température d'équilibre, isotherme...).
3. Additionner les $\Delta S$ de chaque étape.
4. Ne **jamais** utiliser $Q_{réel}/T$ : pour une transformation irréversible, $\Delta S_{syst} > Q_{réel}/T$.

Seule exception : une transformation isotherme **totalement réversible** (une pile plongée dans un thermostat), où $Q_{rév}$ est la chaleur réellement échangée et $\Delta S = Q_{rév}/T$.

## Exemple d'examen : eau surfondue

Solidification à l'air libre d'une mole d'eau liquide surfondue à $-5\,°C$. À $0\,°C$, la solidification est réversible (une variation $dT$ inverse le processus) ; à $-5\,°C$, elle ne l'est pas. Chemin :

$$\Delta S_{268} = \underbrace{C_{P,\ell}\ln\frac{273}{268}}_{\text{chauffage de l'eau}} + \underbrace{\frac{-\Delta_{fus}H}{273}}_{\text{solidification à 0 °C}} + \underbrace{C_{P,s}\ln\frac{268}{273}}_{\text{refroidissement de la glace}}$$

Le résultat est **négatif** (le système s'ordonne), et pourtant la transformation est spontanée : il faut regarder l'univers, voir [[Entropie de l'univers et création d'entropie]].

## Pièges

- Températures en kelvins, $\ln$ et non $\log$.
- Signe de $\Delta_{fus}H$ : la solidification a $-\Delta_{fus}H$.
- $\Delta S_{syst}$ est le même pour les chemins réversible et irréversible ; c'est $\Delta S_{ext}$ qui diffère.
