# Relativité

Retour à [[PHYS2022-2 - Physique 3 Ondes et quanta]] · précédent : [[Polarisation et diffusion]] · suivant : [[Quanta et dualité onde-particule]]

> [!info] Poids à l'examen
> Aucune question complète sur la relativité dans les quatre examens disponibles. Matière au programme malgré tout : viser les postulats, $\gamma$ et $E^2=p^2c^2+m^2c^4$.

## Pourquoi

Maxwell prédit une vitesse $c$ sans dire par rapport à quoi. On imagine un support, l'**éther** ; l'expérience de **Michelson-Morley** cherche le mouvement de la Terre dans celui-ci et ne trouve **rien**. Par ailleurs, la force entre un conducteur et une charge est magnétique dans un référentiel et électrique dans l'autre : $\vec E$ et $\vec B$ sont relatifs.

![[phys3-michelson.svg|740]]

**Montage** : une lame semi-réfléchissante envoie la lumière dans deux bras perpendiculaires, puis recombine les faisceaux. Un vent d'éther rendrait les deux trajets inégaux en durée, et les franges se déplaceraient en tournant l'appareil. Elles ne bougent pas.

## Les deux postulats (Einstein, 1905)

1. Les lois de la physique sont les mêmes dans tous les référentiels inertiels.
2. La vitesse de la lumière dans le vide est $c$ dans tous les référentiels inertiels.

## Dilatation du temps

![[phys3-horloge-lumiere.svg|740]]

Horloge à lumière : un éclair fait un trajet vertical de durée $t_0$ dans le référentiel de l'horloge, donc de longueur $ct_0$. Vu d'un référentiel où l'horloge avance à $v$, le trajet est oblique, plus long, mais parcouru à la **même** vitesse $c$ :

$$(ct)^2=(vt)^2+(ct_0)^2\;\Rightarrow\;\boxed{t=\gamma t_0,\qquad\gamma=\frac1{\sqrt{1-v^2/c^2}}\geq1}$$

Une horloge en mouvement bat plus lentement.

**Muons** : durée de vie propre 2,2 µs, soit au plus $6{,}6\cdot10^2$ m sans relativité. À $0{,}99c$, $\gamma\approx7{,}1$ et ils parcourent environ $4{,}6\cdot10^3$ m (slide : $4{,}8\cdot10^3$) ; ils atteignent le sol.

## Composition des vitesses

$$v_{X/Z}=\frac{v_1+v_2}{1+v_1v_2/c^2}$$

Si $v_1=c$, le résultat est $c$. Si $v_1,v_2\ll c$, on retrouve Galilée.

## Énergie et quantité de mouvement

$$p=\gamma mv,\qquad K=(\gamma-1)mc^2,\qquad E=\gamma mc^2=K+mc^2$$

$$\boxed{E^2=p^2c^2+m^2c^4}$$

- au repos : $E=mc^2$ ;
- à basse vitesse : $\gamma\approx1+\frac{v^2}{2c^2}$, donc $K\approx\frac12mv^2$ ;
- masse nulle (photon) : $\boxed{E=pc}$, base de la pression de radiation.

## Relativité générale (1916)

- **Principe d'équivalence** : masse grave et masse inerte sont égales ; un champ de gravitation est localement indiscernable d'une accélération.
- La gravitation est une **courbure** de l'espace-temps, qui dévie aussi la lumière.
- Des masses **accélérées** émettent des **ondes gravitationnelles**, comme les charges accélérées émettent des ondes électromagnétiques.

**Détection** : un interféromètre de Michelson aux bras de 4 km (**LIGO**) compare les deux trajets ; première détection le **14 septembre 2015**. Projet suivant : **Einstein Telescope**, triangle de 10 km de côté, à 200-300 m sous terre.

![[phys3-ligo.svg|740]]

Même principe que Michelson-Morley. Au repos, les deux faisceaux arrivent en opposition et le détecteur ne voit rien. Au passage de l'onde, la différence de longueur des bras les déphase et de la lumière apparaît.

## Où relire

- contexte : [[PHYS2022-2_Nguyen_2627_07.pdf#page=6|slide 7-6]] à [[PHYS2022-2_Nguyen_2627_07.pdf#page=8|slide 7-8]] ; vitesses : [[PHYS2022-2_Nguyen_2627_07.pdf#page=9|slide 7-9]] ; temps : [[PHYS2022-2_Nguyen_2627_07.pdf#page=10|slide 7-10]] à [[PHYS2022-2_Nguyen_2627_07.pdf#page=13|slide 7-13]] ; énergie : [[PHYS2022-2_Nguyen_2627_07.pdf#page=14|slide 7-14]], [[PHYS2022-2_Nguyen_2627_07.pdf#page=15|slide 7-15]]
- relativité générale : [[PHYS2022-2_Nguyen_2627_07.pdf#page=36|slide 7-36]] ; LIGO : [[PHYS2022-2_Nguyen_2627_07.pdf#page=39|slide 7-39]], [[PHYS2022-2_Nguyen_2627_07.pdf#page=40|slide 7-40]] ; Einstein Telescope : [[PHYS2022-2_Nguyen_2627_07.pdf#page=41|slide 7-41]] à [[PHYS2022-2_Nguyen_2627_07.pdf#page=44|slide 7-44]]
