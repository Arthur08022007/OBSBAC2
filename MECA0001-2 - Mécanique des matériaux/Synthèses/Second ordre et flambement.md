# Second ordre et flambement

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Calcul de flèches]] · suivant : [[Questions de théorie - Mécanique des matériaux|Questions de théorie]]

## Second ordre

Au **1er ordre**, l'équilibre s'écrit sur la structure **non déformée** (poutre parfaitement droite). Au **2e ordre**, on l'écrit sur la **déformée**.

Une poutre comprimée par $N$ et fléchie ($M_0$, $f_0$) voit son moment amplifié : $M = M_0 + Nf$. Ce moment augmente $f$, qui augmente à son tour $M$… Le processus **converge** vers :

$$f_{2} = \frac{f_0}{1 - \dfrac{N}{N_{cr}}} \qquad M_{2} = M_0 + N\,f_2 \quad\left(\approx \frac{M_0}{1 - N/N_{cr}}\right)$$

Si $N \to N_{cr}$, l'amplification tend vers l'infini : c'est le **flambement**.

## Flambement (Euler)

Instabilité d'une barre **comprimée** :

$$\boxed{N_{cr} = \frac{\pi^2 EI}{L_{fl}^2}} \qquad L_{fl} = K\,L$$

- $I$ est l'inertie de **flexion** dans le plan où la barre flambe. Si rien ne l'en empêche, elle flambe selon l'axe **faible** : il faut vérifier les **deux plans** (xy et xz).
- Le fait que la barre soit **aussi fléchie** ne change **pas** $N_{cr}$.
- Barre parfaitement droite : rien ne se passe, puis flambement brutal à $N_{cr}$. Barre imparfaite ou déjà fléchie : la flèche croît progressivement et tend vers $N_{cr}$.
- Mode $n$ : $N = n^2\pi^2EI/L_{fl}^2$. Sans mode imposé, c'est $n = 1$.

### Longueur de flambement

$L_{fl}$ = distance entre **deux points d'inflexion** de la déformée de flambement.

| Cas | Appuis | Déplacement latéral | $K$ |
| --- | --- | --- | --- |
| a | rotule - rotule | bloqué | **1** |
| b | encastrement - rotule | bloqué | **0,7** |
| c | encastrement - encastrement | bloqué | **0,5** |
| d | encastrement - libre (console) | libre | **2** |
| e | encastrement mobile (sans rotation) - rotule | libre | **2** |
| f | encastrement - encastrement mobile (translation libre) | libre | **1** |

Si le déplacement latéral est bloqué, $L_{fl} \le L$ ; sinon, $L_{fl} \ge L$.

### Contrainte critique et élancement

$$\sigma_{cr} = \frac{N_{cr}}{A} = \frac{\pi^2E}{\lambda^2} \qquad \lambda = \frac{L_{fl}}{i} \qquad i = \sqrt{\frac IA}$$

> [!warning] $N_{cr}$ n'est **pas** la vraie charge maximale. La résistance se vérifie sur la section **au 2e ordre** :
> $$\sigma_{max} = \frac{N}{A} + \frac{(N f_2 + M_0)\,y}{I} \le R$$
> et non avec $\sigma_{cr}$.

## Méthode (TP15, question d'examen classique)

1. Identifier les appuis dans **chaque plan**, puis $K$ et $L_{fl}$.
2. $N_{cr}$ dans les deux plans ($I_y$ et $I_z$) et vérification $N < N_{cr}$.
3. Flèche au 1er ordre $f_0$ par les [[Calcul de flèches|cas de base]] (« sans intégration »), puis $f_2 = f_0/(1 - N/N_{cr})$, avec le $N_{cr}$ **du plan de flexion**.
4. $M_2 = M_0 + Nf_2$ dans la section critique (encastrement, mi-portée).
5. $\sigma = N/A \pm M_2/W$ : $\sigma_{max}$ et $\sigma_{min}$, comparés à $R_e$.

## Exemples résolus

- [[TP15_Flambement.pdf]] :
  - ex. 60 : configurations idéale et imparfaite ;
  - ex. 270 : poutre en sapin $12\times12$ rotulée, $Q$ à mi-portée et $P$ axial, $N_{cr} = 199$ kN, $f_2 = 3{,}65$ cm, $M_2 = 859{,}5$ kN·cm ;
  - examen 2010-2011 S2 Q3 : HE 160 B en console avec $m = 20$ kN·m et $P = 100$ kN, $L_{fl} = 12$ m, $N_{cr} = 350$ kN (axe fort) et $125$ kN (axe faible), $f_2 = 9{,}86$ cm, $M = 2986$ kN·cm, $\sigma = -11{,}4$ et $+7{,}7$ kN/cm².

> [!info] La synthèse 2019 (p. 12) reprend le même examen mais indique $A = 2492$ cm², ce qui est une coquille : l'aire du HE 160 B vaut $A = 54{,}25$ cm².

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=64|Cahier de TP p. 64-67]] (tableau des $K$ p. 66)
- [[2019 - Synthèse.pdf#page=10|Synthèse 2019 p. 10-12]] et p. 31-32
- [[MECA0001-2 - Mécanique des matériaux/support de cours/synthèses/2021 - Synthèse.pdf|Synthèse 2021]], § 9
