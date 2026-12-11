# Entropie

## Définition

Le [[Cycle de Carnot]] montre que, pour tout cycle réversible, $\oint \delta Q_{rév}/T = 0$. La quantité $\delta Q_{rév}/T$ est donc la différentielle **exacte** d'une fonction d'état, alors que $\delta Q$ est inexacte ($1/T$ est un facteur intégrant). On définit l'**entropie** $S$ :

$$\boxed{dS = \frac{\delta Q_{rév}}{T}} \qquad [S] = \text{J K}^{-1}$$

$dS$ est la variation d'entropie d'un système fermé qui évolue entre deux états voisins à la température $T$. $S$ est **extensive** et c'est une **fonction d'état** : $\Delta S$ ne dépend que des états initial et final.

## Inégalité de Clausius

Entre deux états donnés, $\Delta U$ est la même par tous les chemins. Or le travail reçu est **minimal** pour le chemin réversible ($W_{rév} < W_{irrév}$, que ce soit pour une détente ou une compression). Donc $Q_{rév} > Q_{irrév}$, et

$$dS = \frac{\delta Q_{rév}}{T} \ge \frac{\delta Q}{T} \qquad \begin{cases} = & \text{transformation réversible} \\ > & \text{transformation irréversible (spontanée, naturelle)} \end{cases}$$

Conséquence directe : pour un système **isolé** ou **adiabatique** ($\delta Q = 0$), et en particulier pour l'**univers**,

$$\Delta S \ge 0$$

L'entropie d'un système isolé ne peut qu'augmenter, et elle est constante à l'équilibre ou pour une évolution réversible. Voir [[Entropie de l'univers et création d'entropie]].

## Interprétation statistique (Boltzmann)

$$S = k\ln\Omega, \qquad k = \frac{R}{N_A} = 1{,}3806\times10^{-23}\ \text{J K}^{-1}$$

$\Omega$ est le nombre de **microétats** (états microscopiques) compatibles avec l'état macroscopique. $S$ mesure le **désordre moléculaire**.

Un état macroscopique est d'autant plus probable qu'il correspond à beaucoup de microétats. Avec 4 molécules dans deux compartiments, la probabilité de les trouver toutes du même côté vaut $(1/2)^4 = 1/16$, alors que « 2 de chaque côté » vaut $6/16$. Pour une mole, $(1/2)^{6\cdot10^{23}} \approx 10^{-1{,}8\cdot10^{23}}$ : jamais observé. L'évolution spontanée va vers l'état le plus probable, donc $\Omega$ et $S$ augmentent.

### Retrouver la détente isotherme

Une particule a un nombre d'états proportionnel à $V$ ; $nN_A$ particules en ont $\Omega \propto V^{nN_A}$. Donc

$$\Delta S = k\ln\frac{\Omega_2}{\Omega_1} = k\,nN_A\ln\frac{V_2}{V_1} = nR\ln\frac{V_2}{V_1}$$

identique au résultat thermodynamique de [[Calcul de la variation d'entropie]], que la détente soit réversible ou non.

### Deux formes de désordre

- **Spatial** : un cristal parfait à 0 K a $\Omega = 1$, donc $S = 0$ ; un cristal réel à $T$ a des vibrations et des lacunes, donc $S > 0$.
- **Énergétique** : la distribution des vitesses des molécules d'un gaz s'élargit quand $T$ augmente.

## Ce qui fait augmenter $S_{système}$

Détente d'un gaz, vaporisation, fusion, sublimation, augmentation de $T$, mise en solution, mélange de gaz, réaction qui forme du gaz à partir de phases condensées ($\Delta\nu_g > 0$, par exemple $\text{CaCO}_3(s) \to \text{CaO}(s) + \text{CO}_2(g)$).

## Remarques sur la spontanéité

- Le premier principe n'impose aucune restriction sur le sens des processus ; le deuxième permet de prévoir le sens des transformations spontanées.
- Une transformation réversible n'est **jamais** spontanée : c'est une suite d'états d'équilibre.
- Les réactions chimiques sont toujours irréversibles, sauf les réactions électrochimiques guidées ($\Delta V = \varepsilon - d\varepsilon$) et les déplacements d'équilibre guidés.
- Il faut fournir du travail pour réaliser la transformation inverse d'une transformation spontanée (réfrigérateur, électrolyse).
