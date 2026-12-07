# Force centrale

## Définition

Une force est **centrale** quand sa direction passe constamment par un point fixe $O$, le centre de force : $\mathbf F = m\,\varphi(r)\,\mathbf e_r$.

## Le mouvement est plan

On multiplie Newton $m\ddot{\mathbf s} = \mathbf F$ vectoriellement par $\mathbf s$. Comme $\mathbf F\parallel\mathbf s$ :

$$\mathbf s\wedge\ddot{\mathbf s} = \frac{d}{dt}(\mathbf s\wedge\dot{\mathbf s}) = 0 \quad\Rightarrow\quad \mathbf s\wedge\dot{\mathbf s} = \mathbf h = \mathbf s_0\wedge\mathbf v_0$$

$\mathbf h$ est le moment cinétique par unité de masse, constant. Puisque $\mathbf s\cdot\mathbf h = \mathbf s\cdot(\mathbf s\wedge\dot{\mathbf s}) = 0$ à tout instant, le mouvement reste dans le plan perpendiculaire à $\mathbf h$, passant par $O$ et contenant $\mathbf s_0$ et $\mathbf v_0$. C'est une question de théorie classique (voir [[Questions de théorie]]).

## Démarche d'exercice

1. Montrer que le mouvement est plan.
2. Écrire l'accélération en [[Coordonnées polaires et cylindriques|coordonnées polaires]].
3. Projeter Newton sur $\mathbf e_r$ et $\mathbf e_\theta$.
4. Selon $\mathbf e_\theta$ : $\frac1r\frac{d}{dt}(r^2\dot\theta) = 0$, d'où la **1re intégrale première** $r^2\dot\theta = h$ (conservation du moment cinétique).
5. L'injecter dans l'équation selon $\mathbf e_r$ : $\ddot r - \dfrac{h^2}{r^3} = \varphi(r)$.
6. Multiplier par $\dot r$ et intégrer : **2e intégrale première** (énergie), qui ne dépend que de $r$.
7. Fixer les constantes avec les conditions initiales.

Pour justifier la conservation de l'énergie : vérifier que $\mathbf F/m = -\nabla(V/m) = -\frac{\partial (V/m)}{\partial r}\mathbf e_r$.

## Force en $1/r^2$ (gravitation)

Loi de la gravitation : $\mathbf F_{12} = -\dfrac{Gm_1m_2}{r^2}\,\mathbf e_{12}$. Avec $\mathbf F = -\dfrac{\mu m}{r^2}\mathbf e_r$ ($\mu = GM$) :

$$\frac12\dot r^2 + \underbrace{\frac{h^2}{2r^2} - \frac{\mu}{r}}_{\tilde v(r)} = e$$

Lecture du [[Diagramme de potentiel]] de $\tilde v(r)$ :

- $e = \min\tilde v$ (en $r = h^2/\mu$) : orbite **circulaire** ;
- $\min\tilde v < e < 0$ : $r$ oscille entre $r_{\min}$ et $r_{\max}$, orbite **elliptique** ;
- $e\ge 0$ : orbite **ouverte**, le point part à l'infini après un passage au périgée.

## Trajectoire : formule de Binet

On pose $u = 1/r$ et on change de variable $t\to\theta$ avec $\dot\theta = hu^2$, d'où $\dot r = -h\,\dfrac{du}{d\theta}$. Pour une force radiale $F_r(r)$ :

$$\frac{d^2u}{d\theta^2} + u = -\frac{F_r}{m\,h^2u^2}$$

Pour la gravitation, le second membre vaut $\mu/h^2$ et la solution est une conique :

$$r(\theta) = \frac{p}{1 + \varepsilon\cos\theta}, \qquad p = \frac{h^2}{\mu}, \qquad \varepsilon = \sqrt{1 + \frac{2eh^2}{\mu^2}}$$

| $\varepsilon$ | Orbite |
| --- | --- |
| $0$ | cercle, $r = p$ |
| $]0, 1[$ | ellipse, $r\in\left[\frac{p}{1+\varepsilon}, \frac{p}{1-\varepsilon}\right]$ |
| $1$ | parabole (ouverte) |
| $> 1$ | hyperbole (ouverte) |

Pour vérifier qu'une trajectoire donnée est possible : la remplacer dans l'équation de Binet ou dans l'intégrale première, qui doit être identiquement vérifiée.

## Suite

Applications aux planètes et satellites : [[Lois de Kepler et orbites]]. Les forces centrales sont la Q2 de nombreux examens.
