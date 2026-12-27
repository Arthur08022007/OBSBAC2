# Équations de Maxwell et ondes électromagnétiques

Retour à [[PHYS2022-2 - Physique 3 Ondes et quanta]] · précédent : [[Ondes stationnaires et battements]] · suivant : [[Énergie et rayonnement électromagnétiques]]

> [!warning] Sujet récurrent
> 30 points en **septembre 2025** et 30 en **janvier 2026**. La dérivation de l'équation d'onde est demandée les deux fois.

## Les quatre équations

| Loi | Forme intégrale (vide) | Forme locale | Sens physique |
| --- | --- | --- | --- |
| Gauss | $\oint\vec E\cdot d\vec A=\dfrac{q}{\varepsilon_0}$ | $\nabla\cdot\vec E=\dfrac\rho{\varepsilon_0}$ | les charges sont les sources de $\vec E$ |
| Gauss magnétique | $\oint\vec B\cdot d\vec A=0$ | $\nabla\cdot\vec B=0$ | pas de monopôle magnétique |
| Faraday | $\oint\vec E\cdot d\vec l=-\dfrac{d}{dt}\int\vec B\cdot d\vec A$ | $\nabla\wedge\vec E=-\dfrac{\partial\vec B}{\partial t}$ | un $\vec B$ variable crée $\vec E$ |
| Ampère-Maxwell | $\oint\vec B\cdot d\vec l=\mu_0\left(I+\varepsilon_0\dfrac{d}{dt}\int\vec E\cdot d\vec A\right)$ | $\nabla\wedge\vec B=\mu_0\left(\vec J+\varepsilon_0\dfrac{\partial\vec E}{\partial t}\right)$ | un courant **ou un $\vec E$ variable** crée $\vec B$ |

Dans la matière, le formulaire remplace $\varepsilon_0\to\kappa\varepsilon_0$ et $\mu_0\to\kappa_m\mu_0$.

> [!info] Le courant de déplacement
> C'est l'apport de Maxwell : $I_d=\varepsilon_0\,d\Phi_E/dt$. Sans lui, la loi d'Ampère se contredit entre les plaques d'un condensateur en charge, où aucun courant ne passe. Avec lui, $\vec E$ et $\vec B$ s'engendrent mutuellement : l'onde devient possible.

## De la forme locale à la forme intégrale

Deux théorèmes suffisent :

- **Ostrogradski** (volume → surface fermée) : $\int_V\nabla\cdot\vec A\,dV=\oint_S\vec A\cdot d\vec S$
- **Stokes** (surface → contour) : $\int_S(\nabla\wedge\vec A)\cdot d\vec S=\oint_C\vec A\cdot d\vec l$

**Divergences** : on intègre sur un volume $V$ quelconque.

$$\int_V\nabla\cdot\vec E\,dV=\int_V\frac{\rho}{\varepsilon_0}dV\;\xrightarrow{\text{Ostr.}}\;\oint_S\vec E\cdot d\vec S=\frac{q}{\varepsilon_0}$$

De même, $\nabla\cdot\vec B=0$ donne $\oint\vec B\cdot d\vec S=0$.

**Rotationnels** : on intègre sur une surface $S$ fixe, de bord $C$.

$$\int_S(\nabla\wedge\vec E)\cdot d\vec S=-\int_S\frac{\partial\vec B}{\partial t}\cdot d\vec S\;\xrightarrow{\text{Stokes}}\;\oint_C\vec E\cdot d\vec l=-\frac{d}{dt}\int_S\vec B\cdot d\vec S$$

$$\oint_C\vec B\cdot d\vec l=\mu_0\int_S\vec J\cdot d\vec S+\mu_0\varepsilon_0\frac d{dt}\int_S\vec E\cdot d\vec S$$

**Réciproque** : les égalités valant pour *tout* volume et *toute* surface, les intégrandes sont égaux. Les deux formes sont **équivalentes**.

## Équations d'onde

**Hypothèses** : vide, $\rho=0$ et $\vec J=0$.

On prend le rotationnel de Faraday, avec l'identité du formulaire $\nabla\wedge(\nabla\wedge\vec E)=\nabla(\nabla\cdot\vec E)-\nabla^2\vec E$ :

$$\underbrace{\nabla(\nabla\cdot\vec E)}_{=0}-\nabla^2\vec E=-\frac{\partial}{\partial t}(\nabla\wedge\vec B)=-\varepsilon_0\mu_0\frac{\partial^2\vec E}{\partial t^2}$$

$$\boxed{\nabla^2\vec E=\varepsilon_0\mu_0\frac{\partial^2\vec E}{\partial t^2},\qquad\nabla^2\vec B=\varepsilon_0\mu_0\frac{\partial^2\vec B}{\partial t^2}}$$

La seconde s'obtient de même, à partir du rotationnel d'Ampère-Maxwell puis de Faraday et $\nabla\cdot\vec B=0$. Par identification avec $\nabla^2y=\frac1{v^2}\partial^2_ty$ :

$$\boxed{c=\frac1{\sqrt{\varepsilon_0\mu_0}}=299\,792\,458\ \mathrm{m/s}}$$

La valeur coïncide avec la vitesse mesurée de la lumière : **la lumière est une onde électromagnétique**.

## L'onde plane

### Elle est solution

Pour $\vec E=\vec E_0\,e^{i(\vec k\cdot\vec r-\omega t)}$, $\vec E_0$ constant et $\vec k\cdot\vec r=k_xx+k_yy+k_zz$. Chaque dérivée spatiale sort un facteur $ik_j$, chaque dérivée temporelle un facteur $-i\omega$ :

$$\nabla^2\vec E=-(k_x^2+k_y^2+k_z^2)\vec E=-k^2\vec E,\qquad\frac{\partial^2\vec E}{\partial t^2}=-\omega^2\vec E$$

L'équation d'onde est vérifiée si et seulement si $k^2=\omega^2/c^2$, soit $\boxed{\omega=ck}$.

### Le trièdre $(\vec k,\vec E,\vec B)$

![[phys3-onde-plane.svg|720]]

Sur une telle onde, $\nabla\to i\vec k$ et $\partial_t\to-i\omega$. Les équations de Maxwell deviennent algébriques :

| Maxwell | devient | donc |
| --- | --- | --- |
| $\nabla\cdot\vec E=0$ | $\vec k\cdot\vec E=0$ | $\vec E\perp\vec k$ |
| $\nabla\cdot\vec B=0$ | $\vec k\cdot\vec B=0$ | $\vec B\perp\vec k$ |
| $\nabla\wedge\vec E=-\partial_t\vec B$ | $\vec k\wedge\vec E=\omega\vec B$ | $\vec B\perp\vec E$, sens direct |

L'onde est **transverse** et $(\vec k,\vec E,\vec B)$ est un trièdre orthogonal droit. En norme, $kE=\omega B$ :

$$\boxed{\vec B=\frac{\vec k\wedge\vec E}{\omega},\qquad B=\frac Ec}$$

$\vec E$ et $\vec B$ sont **en phase**. La direction de $\vec k$ est celle de la **propagation**, perpendiculaire aux fronts d'onde ; c'est aussi celle du transport d'énergie (vecteur de Poynting).

## Mesurer $c$

| Qui | Méthode | Résultat |
| --- | --- | --- |
| Galilée | lanternes | trop rapide pour conclure |
| Roemer, 1675 | éclipses d'un satellite de Jupiter | $c\geq2{,}3\cdot10^8$ m/s (Huygens) |
| Fizeau, 1849 | roue dentée | $3{,}1\cdot10^8$ m/s |
| depuis 1983 | valeur **fixée** | elle définit le mètre |

![[phys3-fizeau.svg|760]]

**Fizeau** : la lumière passe par un creux de la roue, va au miroir et revient. Si la roue a tourné d'une demi-période de denture pendant l'aller-retour, une dent bloque le retour. Le temps très court $2d/c$ est ainsi ramené à une vitesse de rotation : $c=4dNf$. *(Le nombre de dents et la vitesse de rotation sont les valeurs historiques, pas celles des slides.)*

Hertz (1887) produit et détecte les premières ondes électromagnétiques artificielles.

![[phys3-hertz.svg|740]]

**Hertz** : la décharge de l'éclateur accélère des charges, qui rayonnent. L'onde induit un courant dans l'anneau, non relié à l'émetteur, et une petite étincelle y apparaît.

## Spectre

Du plus grand $\lambda$ au plus petit : radio, micro-ondes, infrarouge, **visible (environ 700 nm rouge à 400 nm violet)**, ultraviolet, X, gamma. Mêmes équations, même $c$ dans le vide ; seule la fréquence change.

## Où relire

- Maxwell : [[PHYS2022-2_Nguyen_2627_05.pdf#page=4|slide 5-4]], [[PHYS2022-2_Nguyen_2627_05.pdf#page=5|slide 5-5]] ; opérateurs et théorèmes : [[PHYS2022-2_Nguyen_2627_05.pdf#page=6|slide 5-6]], [[PHYS2022-2_Nguyen_2627_05.pdf#page=7|slide 5-7]] ; locale ↔ intégrale : [[PHYS2022-2_Nguyen_2627_05.pdf#page=8|slide 5-8]]
- équations d'onde : [[PHYS2022-2_Nguyen_2627_05.pdf#page=9|slide 5-9]], [[PHYS2022-2_Nguyen_2627_05.pdf#page=10|slide 5-10]] ; mesures de $c$ : [[PHYS2022-2_Nguyen_2627_05.pdf#page=11|slide 5-11]] ; Hertz : [[PHYS2022-2_Nguyen_2627_05.pdf#page=12|slide 5-12]] ; spectre : [[PHYS2022-2_Nguyen_2627_05.pdf#page=13|slide 5-13]]
- la vérification de l'onde plane et le trièdre sont rédigés d'après l'énoncé de janvier 2026 : [[PHYS2022_Examen_25-26_S1.pdf#page=3|p. 3]]
