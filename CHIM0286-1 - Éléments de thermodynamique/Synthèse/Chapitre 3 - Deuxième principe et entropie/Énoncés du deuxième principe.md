# Énoncés du deuxième principe

## Machine thermique

Une **machine thermique** convertit de la chaleur en travail. Elle décrit un **cycle** ($\Delta U = 0$ sur un cycle) et, à chaque cycle :

1. elle reçoit une chaleur $Q_h > 0$ d'une source chaude à $T_h$ ;
2. elle en convertit une fraction en travail $W < 0$ (fourni à l'extérieur) ;
3. elle rejette le reste, $Q_c < 0$, vers une source froide à $T_c$.

La chaleur circule dans la machine par un **fluide caloporteur** (l'eau d'une centrale thermique par exemple). Le premier principe donne $-W = Q_h + Q_c$ et le **rendement** vaut

$$\eta = \frac{-W}{Q_h} = 1 + \frac{Q_c}{Q_h} = 1 - \frac{|Q_c|}{Q_h} < 1$$

La conversion travail → chaleur peut être totale (frottement), mais la conversion chaleur → travail ne l'est jamais : c'est le contenu du deuxième principe.

## Réservoir thermique (thermostat)

Un **réservoir thermique** est un corps qui peut céder ou recevoir de la chaleur indéfiniment sans que sa température change, parce que sa capacité calorifique est très grande devant les chaleurs échangées. Exemples : l'atmosphère, les océans, les lacs ; un système biphasique (mélange eau-glace, liquide-vapeur saturés) ; un four industriel, le circuit primaire d'une centrale. Un thermostat fonctionne toujours **réversiblement** (voir [[Entropie de l'univers et création d'entropie]]).

## Énoncé de Kelvin-Planck

> Il est impossible de concevoir une machine décrivant un cycle et qui n'aurait d'autre effet que de produire un travail et d'échanger de la chaleur avec un **seul** réservoir thermique.

Autrement dit, $\eta = 1$ (soit $Q_c = 0$) est impossible : une machine motrice a besoin de deux sources.

## Énoncé de Clausius

> Il est impossible de concevoir une machine décrivant un cycle qui n'aurait d'autre effet que de transmettre de la chaleur d'un milieu à basse température vers un milieu à haute température.

Un réfrigérateur ou une pompe à chaleur ne fonctionne donc qu'en recevant du travail (voir [[Réfrigérateurs et pompes à chaleur]]).

## Principes de Carnot

1. Aucune machine ne peut avoir un rendement plus élevé qu'une machine **réversible** fonctionnant entre les mêmes réservoirs thermiques.
2. Toutes les machines réversibles fonctionnant entre les mêmes réservoirs ont le **même** rendement, $\eta = 1 - T_c/T_h$ (voir [[Cycle de Carnot]]).

Kelvin-Planck, Clausius et Carnot sont **trois présentations équivalentes** du deuxième principe : la violation de l'un entraîne celle des autres (démonstration en annexe II-(a) du syllabus).

## Machines à mouvement perpétuel

- **De première espèce** : une machine qui produit du travail sans rien consommer. Elle viole le **premier** principe.
- **De deuxième espèce** : une machine qui respecte le premier principe mais convertit intégralement la chaleur d'une seule source en travail. Elle viole le **deuxième** principe (Kelvin-Planck).

## Pièges

- Le deuxième principe ne limite que la conversion **chaleur → travail**, pas l'inverse.
- Les rendements réels sont toujours inférieurs au rendement de Carnot à cause des irréversibilités (frottements, transferts de chaleur sous un écart de température fini).
