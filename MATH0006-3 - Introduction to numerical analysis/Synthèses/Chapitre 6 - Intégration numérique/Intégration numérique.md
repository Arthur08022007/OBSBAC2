# Intégration numérique

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Dérivation numérique et Richardson]] · suivant : [[Équations différentielles]]

*Repère : 🔴 = absent du formulaire de janvier 2026, à connaître par cœur.*

> [!warning] Tombé à l'examen
> **Janvier 2026** (10 pts) : énergie photovoltaïque, points mal espacés. **Janvier 2025** (3 pts) : Romberg contre trapèzes. Cours : principe de Romberg (2018), Romberg = Simpson (2015), intérêt des racines de Legendre (2015, 2017).

On veut $\int_a^bf(x)dx$ sans supposer qu'on connaît une primitive.

## Newton-Cotes

On interpole $f$ en des points équidistants, puis on intègre le polynôme.

![[ananum-trapeze-simpson.svg|740]]

| Formule sur $[a,b]$ | $\int_a^bf\approx$ | Exacte jusqu'au degré 🔴 |
| --- | --- | :-: |
| Trapèze (2 points) | $\frac{b-a}2\left[f(a)+f(b)\right]$ | 1 |
| Simpson (3 points) | $\frac{b-a}6\left[f(a)+4f(\frac{a+b}2)+f(b)\right]$ | **3** |
| Simpson 3/8 (4 points) | $\frac{b-a}8\left[f(a)+3f(\frac{2a+b}3)+3f(\frac{a+2b}3)+f(b)\right]$ | 3 |

*(Complément : la colonne de droite. Simpson gagne un degré « gratuit » par symétrie. Simpson 3/8 est dans le formulaire, pas dans les slides.)*

## Formules composites

Un polynôme de haut degré n'a pas de sens (il oscille). On découpe plutôt $[a,b]$ en intervalles de pas $h$ :

> [!danger] 🔴 Pas dans le formulaire
> $$T_h=h\left[\frac{f(a)+f(b)}2+\sum f(\text{points intérieurs})\right]$$
>
> $$S_h=\frac h3\left[f(a)+4f(a+h)+2f(a+2h)+4f(a+3h)+\dots+4f(b-h)+f(b)\right]$$
>
> $$\boxed{I-T_h=-\frac{b-a}{12}h^2f''(\xi)}\quad\text{pour un certain }\xi\in[a,b]\qquad\text{(ordre 2)}$$

Simpson composite exige un nombre **pair** d'intervalles, donc un nombre impair de points.

*(Complément)* 🔴 Simpson composite est d'ordre 4 : $I-S_h=-\frac{b-a}{180}h^4f^{(4)}(\xi)$, avec $h$ la distance entre deux points voisins.

## Romberg

C'est [[Dérivation numérique et Richardson#Extrapolation de Richardson|Richardson]] appliqué aux trapèzes composites. Leur erreur ne contient que des puissances **paires** de $h$, donc $k=2$. Avec des pas divisés par 2 :

$$I_{0,0}=T_h,\quad I_{1,0}=T_{\frac h2},\quad I_{2,0}=T_{\frac h4}\dots\qquad\boxed{I_{i,j}=\frac{I_{i,j-1}-\left(\frac14\right)^jI_{i-1,j-1}}{1-\left(\frac14\right)^j}}$$

| Colonne $j$ | 0 | 1 | 2 | 3 |
| --- | :-: | :-: | :-: | :-: |
| Nom | trapèzes | Simpson | Boole | |
| Erreur 🔴 | $\mathcal O(h^2)$ | $\mathcal O(h^4)$ | $\mathcal O(h^6)$ | $\mathcal O(h^8)$ |

> [!example]- Démonstration : Romberg sur les trapèzes donne Simpson (janv. 2015)
> Sur un intervalle $[a,b]$ de milieu $m$ et avec $H=b-a$ : $T_H=\frac H2(f_a+f_b)$ et $T_{H/2}=\frac H4(f_a+2f_m+f_b)$.
> $$\frac{4T_{H/2}-T_H}3=\frac H3\left[(f_a+2f_m+f_b)-\tfrac12(f_a+f_b)\right]=\frac H6(f_a+4f_m+f_b)$$
> C'est Simpson.

🔴 **Économie de calcul** : $T_{h/2}=\frac12T_h+\frac h2\sum f(\text{nouveaux points})$. On ne réévalue jamais les anciens points.

> [!note] Vrai ou faux (janv. 2025) : « Romberg est plus précis que les trapèzes composites »
> **Vrai** : il part des mêmes évaluations en $\mathcal O(h^2)$ et les combine pour atteindre $\mathcal O(h^4)$, $\mathcal O(h^6)$… *(Complément : à condition que $f$ soit assez régulière.)*

**Exemple (TP8)**, $\int_0^1e^xdx=1{,}718282$ :

| $h$ | Trapèzes | Simpson | Boole |
| :-: | :-: | :-: | :-: |
| $1$ | 1,859141 | | |
| 1/2 | 1,753931 | 1,718861 | |
| 1/4 | 1,727222 | 1,718319 | **1,718283** |

## Gauss-Legendre

Et si on pouvait **choisir** les points ? Avec $n+1$ points $x_0,\dots,x_n$ quelconques, la formule

$$\int_a^bf(x)dx\approx a_0f(x_0)+\dots+a_nf(x_n),\qquad\text{🔴}\ a_i=\int_a^bl_i(x)dx$$

est exacte jusqu'au degré $n$ ($l_i$ : polynômes de Lagrange). C'est ce qu'on appelle le **degré** de la formule.

> [!danger] 🔴 Théorème de Gauss-Legendre
> Soit $q\ne0$ un polynôme de degré $n+1$ tel que $\int_a^bx^kq(x)dx=0$ pour tout $0\le k\le n$. Si $x_0,\dots,x_n$ sont ses racines, la formule est exacte jusqu'au degré
> $$\boxed{2n+1}$$

C'est **toute la réponse** à « quel est l'intérêt des racines de Legendre ? » : la précision maximale pour un nombre donné d'évaluations. Attention : avec $m$ points, le degré est $2m-1$, **pas** $2m$ (vrai ou faux de janv. 2022).

> [!example]- Pourquoi $2n+1$ ? *(complément)*
> Soit $f$ de degré $\le2n+1$. On divise par $q$ : $f=q\,s+r$, avec $s$ et $r$ de degré $\le n$. Alors $\int qs=0$ par hypothèse, et $f(x_i)=r(x_i)$ puisque $q(x_i)=0$. La formule intègre donc $r$, de degré $\le n$, exactement.

| Racines $x_i$ sur $[-1,1]$ | Poids $a_i$ | Degré exact 🔴 |
| --- | --- | :-: |
| $\pm\sqrt{1/3}$ | $1,\ 1$ | 3 |
| $-\sqrt{3/5},\ 0,\ \sqrt{3/5}$ (racines de $5x^3-3x$) | $\frac59,\ \frac89,\ \frac59$ | 5 |

**Sur un intervalle $[a,b]$**, avec $r_i$ les racines du tableau :

> [!danger] 🔴 Pas dans le formulaire *(ni dans les slides)*
> $$x_i=\frac{b-a}2\,r_i+\frac{a+b}2,\qquad\int_a^bf\,dx\approx\frac{b-a}2\sum_{i=0}^na_if(x_i)$$

**Sur $\int_0^1e^xdx$** : 2 points donnent 1,717896 et 3 points donnent 1,718281. Avec 3 évaluations, Simpson donnait 1,718861.

**Exemple (TP8).** Opération de 5 h, 3 mesures : $x=\frac52\pm\frac52\sqrt{0{,}6}$ et $\frac52$, soit **0,56 h ; 2,5 h ; 4,44 h**. La moyenne est l'intégrale **divisée par 5**.

## Choisir la méthode

| Données | Méthode |
| --- | --- |
| équidistantes, $2^m+1$ points | Romberg |
| 3 points équidistants | Simpson |
| 4 points équidistants | Simpson 3/8, ou Romberg avec $q=\frac13$ |
| espacement irrégulier, ou bornes hors des points | Lagrange, puis intégrer ; ou découper en morceaux |
| on choisit ses points de mesure | Gauss-Legendre |

### Exemple résolu - l'installation photovoltaïque (janv. 2026)

| Heure | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 20 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| $P$ (kW) | *0* | 1 | 3 | 4 | 4 | 2 | 1 | *0* |

Les deux zéros viennent du **texte** (« production nulle de minuit à 7 h et de 20 h à minuit ») : il fallait les ajouter au tableau.

**Heures creuses, 11 h-17 h**, 4 points équidistants, Simpson 3/8 :

$$E=\frac68\,[3+3\cdot4+3\cdot4+2]=\mathbf{21{,}75\ kWh}$$

**Heures pleines, 7 h-11 h**, Simpson : $\frac46[0+4\cdot1+3]=\frac{14}3=4{,}67$ kWh.

**Heures pleines, 17 h-20 h** : les points 17, 19, 20 sont **irréguliers**, donc Lagrange. Avec $t=$ heure $-17$ :

$$P(t)=2\,\frac{(t-2)(t-3)}6+1\cdot\frac{t(t-3)}{2\cdot(-1)},\qquad\int_0^3P\,dt=1{,}5+2{,}25=3{,}75\ \mathrm{kWh}$$

Total en heures pleines : $4{,}67+3{,}75\approx\mathbf{8{,}42\ kWh}$.

> [!warning] L'erreur de la copie corrigée
> 20 h y est remplacé par 21 h pour garder un pas régulier : 2 points perdus. On ne déplace pas une donnée pour arranger la formule.

### Exemple résolu - l'aire entre deux courbes (janv. 2016)

On intègre directement la **différence** : 0 ; 0,07 ; 0,25 ; 0,07 ; 0 aux abscisses 0,15 ; 0,2 ; 0,5 ; 0,8 ; 0,85. Trapèzes aux deux bouts, Simpson au milieu :

$$2\cdot\frac{0{,}05}2\cdot0{,}07+\frac{0{,}6}6\,(0{,}07+4\cdot0{,}25+0{,}07)=0{,}0035+0{,}114=\mathbf{0{,}1175}$$

## Où relire

- Newton-Cotes : [[6.integration_2018.pdf#page=3|slides 3]], [[6.integration_2018.pdf#page=4|4]] ; composites : [[6.integration_2018.pdf#page=5|5]] ; erreur : [[6.integration_2018.pdf#page=6|6]] ; Romberg : [[6.integration_2018.pdf#page=7|7]]
- Gauss-Legendre : [[6.integration_2018.pdf#page=8|8 à 10]]
- exercices : [[2017 - TP8 - Enoncé.pdf#page=1|TP8]] et son [[2016 - TP8 - Solution.pdf#page=1|corrigé]]
