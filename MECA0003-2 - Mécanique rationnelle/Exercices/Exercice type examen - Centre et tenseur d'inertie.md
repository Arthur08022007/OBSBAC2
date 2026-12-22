---
tags:
  - méca-rat
  - exercice
  - inertie
---

# Exercice type examen : centre et tenseur d'inertie

Exercice inventé dans le style du TP 7 ([[Recueil_TP_Mecanique_rationnelle.pdf]], p. 89-108) et des questions d'examen sur la toupie (août 2023, août 2025). Méthode : [[Algo - Centre et tenseur d'inertie]].

Les corrections sont repliées : essaie d'abord seul, puis déplie.

---

## Question A : plaque en demi-couronne

On considère une plaque mince homogène de masse $m$ en forme de **demi-couronne** : c'est la partie $y \geq 0$ de la couronne comprise entre les cercles de centre $O$ et de rayons $a$ et $2a$. La plaque est dans le plan $(O, \mathbf e_x, \mathbf e_y)$, et $\mathbf e_z$ lui est normal.

```
              y
              ▲
          B ●─┴─●  ← bord extérieur (rayon 2a)
          ╱  ╭─╮  ╲
         ╱  ╱   ╲  ╲
        │  │  O  │  │
  ──────┴──┴──●──┴──┴──────► x
      -2a  -a     a   2a=A
```

- **i.** Déterminez la position du centre d'inertie $C$ à l'aide d'un théorème de Guldin. Justifiez que le théorème s'applique.
- **ii.** Vérifiez ce résultat par le principe de superposition.
- **iii.** Le point $C$ appartient-il à la matière ? Commentez.
- **iv.** Déterminez le tenseur d'inertie $\mathbf J_O$ dans la base $(\mathbf e_x, \mathbf e_y, \mathbf e_z)$. Justifiez la forme de la matrice.
- **v.** Déduisez-en le tenseur central $\mathbf J_C$.
- **vi.** Calculez le moment d'inertie par rapport à l'axe passant par $C$, dans le plan de la plaque, à $45°$ de $\mathbf e_x$.
- **vii.** Calculez le moment d'inertie par rapport à l'axe perpendiculaire à la plaque passant par le point $B = (0, 2a, 0)$.

> [!example]- Correction A.i : Guldin
> On fait tourner la demi-couronne autour de l'axe $Ox$ (son diamètre). Elle est entièrement du côté $y \geq 0$ et ne fait que **toucher** l'axe, sans le traverser : le 2ᵉ théorème s'applique.
>
> Elle engendre une **coque sphérique pleine** de rayons $a$ et $2a$ :
> $$V = \frac43\pi\big((2a)^3 - a^3\big) = \frac{28}{3}\pi a^3 \qquad \sigma = \frac{\pi\big((2a)^2 - a^2\big)}{2} = \frac{3\pi a^2}{2}$$
>
> $$y_C = \frac{V}{2\pi\sigma} = \frac{\frac{28}{3}\pi a^3}{3\pi^2 a^2} = \boxed{\frac{28a}{9\pi} \approx 0{,}990\,a}$$
>
> Par symétrie par rapport au plan $yOz$, $x_C = 0$. Donc $\mathbf c = \dfrac{28a}{9\pi}\,\mathbf e_y$.

> [!example]- Correction A.ii : superposition
> Demi-couronne = demi-disque de rayon $2a$ ($\Sigma_1$) − demi-disque de rayon $a$ ($\Sigma_2$), avec la même masse surfacique $\rho = \dfrac{m}{3\pi a^2/2}$.
>
> | | Aire | Masse | $y_{C_i}$ |
> |---|---|---|---|
> | $\Sigma_1$ | $2\pi a^2$ | $\frac43 m$ | $\frac{4(2a)}{3\pi} = \frac{8a}{3\pi}$ |
> | $\Sigma_2$ | $\frac{\pi a^2}{2}$ | $\frac13 m$ | $\frac{4a}{3\pi}$ |
>
> $$m\,y_C = \frac43 m\cdot\frac{8a}{3\pi} - \frac13 m\cdot\frac{4a}{3\pi} = \frac{32a - 4a}{9\pi}\,m \quad\Rightarrow\quad y_C = \frac{28a}{9\pi} \checkmark$$

> [!example]- Correction A.iii : C dans la matière ?
> Sur l'axe $Oy$, la matière occupe $a \leq y \leq 2a$. Or $y_C \approx 0{,}990\,a < a$ : $C$ est **dans le trou**, juste sous le bord intérieur.
>
> Le centre d'inertie n'appartient pas forcément au solide (comme pour un cerceau ou un anneau).

> [!example]- Correction A.iv : tenseur en O
> **Forme** : la plaque est dans le plan $z = 0$, donc $J_{xz} = J_{yz} = 0$. Le plan $yOz$ est un plan de symétrie matérielle ($x \to -x$), donc $J_{xy} = 0$. Les axes sont principaux en $O$ : la matrice est **diagonale**.
>
> **Moments** par superposition, avec le demi-disque de masse $\mu$ et de rayon $R$ en son centre : $J_x = J_y = \mu R^2/4$, $J_z = \mu R^2/2$ (la moitié d'un disque complet de masse $2\mu$).
>
> $$J_x^O = \frac43 m\frac{(2a)^2}{4} - \frac13 m\frac{a^2}{4} = \frac{16 - 1}{12}ma^2 = \frac54 ma^2$$
>
> Même calcul pour $J_y^O$. Solide plan : $J_z = J_x + J_y$.
>
> $$\mathbf J_O = ma^2\begin{pmatrix} \frac54 & 0 & 0 \\ 0 & \frac54 & 0 \\ 0 & 0 & \frac52\end{pmatrix}$$
>
> Contrôle : formule de l'anneau $J_x = \frac{m}{4}(R_1^2 + R_2^2) = \frac{m}{4}(4a^2 + a^2)$ ✓

> [!example]- Correction A.v : tenseur central
> Les axes restent principaux en $C$ : $C$ est sur l'axe $Oy$, donc le plan de symétrie $yOz$ passe encore par $C$.
>
> Transport de $O$ vers $C$, avec $d = y_C$ selon $\mathbf e_y$ :
> - axe $x$ : décalé de $y_C$, donc $J_x^C = J_x^O - m y_C^2$
> - axe $y$ : il contient $C$, donc $J_y^C = J_y^O$
> - axe $z$ : décalé de $y_C$, donc $J_z^C = J_z^O - m y_C^2$
>
> Avec $y_C^2 = \dfrac{784a^2}{81\pi^2} \approx 0{,}981\,a^2$ :
>
> $$\mathbf J_C = ma^2\begin{pmatrix} \frac54 - \frac{784}{81\pi^2} & 0 & 0 \\ 0 & \frac54 & 0 \\ 0 & 0 & \frac52 - \frac{784}{81\pi^2}\end{pmatrix} \approx ma^2\begin{pmatrix} 0{,}269 & 0 & 0 \\ 0 & 1{,}25 & 0 \\ 0 & 0 & 1{,}519\end{pmatrix}$$
>
> Contrôle : $J_z^C = J_x^C + J_y^C$ ✓ et $J_x^C < J_x^O$ (le moment est minimal au centre d'inertie) ✓

> [!example]- Correction A.vi : axe incliné
> $\mathbf e = \frac{1}{\sqrt2}(\mathbf e_x + \mathbf e_y)$, et $J_D = \mathbf e\cdot\mathbf J_C\cdot\mathbf e$. Comme $\mathbf J_C$ est diagonal :
> $$J_D = \frac{J_x^C + J_y^C}{2} = \left(\frac54 - \frac{392}{81\pi^2}\right)ma^2 \approx 0{,}760\,ma^2$$

> [!example]- Correction A.vii : axe par B (piège Huygens)
> ❌ **Faux** : $J_B = J_z^O + m(2a)^2 = \frac{13}{2}ma^2$. Huygens ne relie jamais deux points quelconques.
>
> ✅ On passe **par $C$**. La distance de l'axe par $B$ à $C$ vaut $2a - y_C$ :
> $$J_B = J_z^C + m(2a - y_C)^2 = \left(\frac52 ma^2 - my_C^2\right) + m(4a^2 - 4a\,y_C + y_C^2)$$
> $$\boxed{J_B = \left(\frac{13}{2} - \frac{112}{9\pi}\right)ma^2 \approx 2{,}54\,ma^2}$$
>
> L'erreur classique donne un résultat plus de 2,5 fois trop grand.

---

## Question B : toupie composite

Une toupie homogène de masse $m$ est formée :
- d'un **cône plein** de sommet $O$, de hauteur $2a$ et de rayon de base $a$ ;
- surmonté d'une **demi-sphère pleine** de rayon $a$, collée par sa face plane sur la base du cône.

L'axe de révolution est $\mathbf e$. La toupie tourne autour de son sommet $O$ fixe.

```
         ╭───╮        ← demi-sphère (rayon a)
        │     │
   z=2a ├─────┤ B     ← base commune
         ╲   ╱
          ╲ ╱         ← cône (hauteur 2a)
           ●  O (sommet fixe)
```

- **i.** Justifiez que le tenseur d'inertie en $O$ s'écrit $\mathbf J_O = A\,\mathbf I + (\Gamma - A)\,\mathbf e\mathbf e$, sans faire apparaître d'autre vecteur que $\mathbf e$. *(Type août 2025, Q.I.i)*
- **ii.** Quelle est la dimension de $\mathbf J_O$ ? *(Type août 2023, Q.I.i.a)*
- **iii.** Déterminez la distance $h = \|\overrightarrow{OC}\|$ du sommet au centre d'inertie.
- **iv.** Calculez $\Gamma$ et $A$.
- **v.** Déduisez-en le tenseur central $\mathbf J_C$.

On donne :
- cône plein de masse $M$, de hauteur $H$ et de rayon $R$, à son **sommet** : $J_\parallel = \frac{3}{10}MR^2$ et $J_\perp = \frac35 M\left(\frac{R^2}{4} + H^2\right)$ ;
- centre du cône à $\frac34 H$ du sommet.

> [!example]- Correction B.i : forme du tenseur
> La toupie est de **révolution** autour de $\mathbf e$, et $O$ est sur cet axe.
> - Tout plan contenant $\mathbf e$ est un plan de symétrie matérielle : les produits d'inertie avec $\mathbf e$ sont nuls, donc $\mathbf e$ est un axe principal. On note $\Gamma$ son moment.
> - Toute direction $\perp \mathbf e$ se déduit d'une autre par une rotation autour de $\mathbf e$, qui laisse le solide invariant : elles ont toutes le même moment $A$, et elles sont toutes principales.
>
> Dans une base principale $(\mathbf e_1, \mathbf e_2, \mathbf e)$ :
> $$\mathbf J_O = A\,\mathbf e_1\mathbf e_1 + A\,\mathbf e_2\mathbf e_2 + \Gamma\,\mathbf e\mathbf e = A(\mathbf I - \mathbf e\mathbf e) + \Gamma\,\mathbf e\mathbf e = A\,\mathbf I + (\Gamma - A)\,\mathbf e\mathbf e$$
> puisque $\mathbf e_1\mathbf e_1 + \mathbf e_2\mathbf e_2 + \mathbf e\mathbf e = \mathbf I$.

> [!example]- Correction B.ii : dimension
> $\mathbf J = \int(s^2\mathbf I - \mathbf s\mathbf s)\,dm$ : masse × longueur². Donc $[\mathbf J] = ML^2$, en kg·m².

> [!example]- Correction B.iii : centre d'inertie
> **Masses** : $V_{cône} = \frac13\pi a^2(2a) = \frac23\pi a^3$ et $V_{demi\text{-}sph} = \frac23\pi a^3$. Les volumes sont égaux, donc **$m/2$ chacun**.
>
> **Centres** depuis $O$ :
> - cône : $\frac34(2a) = \frac{3a}{2}$
> - demi-sphère : base en $z = 2a$, plus $\frac{3a}{8}$, soit $\frac{19a}{8}$
>
> $$h = \frac{\frac m2\cdot\frac{3a}{2} + \frac m2\cdot\frac{19a}{8}}{m} = \frac12\left(\frac{12a}{8} + \frac{19a}{8}\right) = \boxed{\frac{31a}{16} \approx 1{,}94\,a}$$

> [!example]- Correction B.iv : Γ et A
> **Cône** ($M = m/2$, $R = a$, $H = 2a$), en $O$ :
> $$\Gamma_1 = \frac{3}{10}\frac m2 a^2 = \frac{3}{20}ma^2 \qquad A_1 = \frac35\frac m2\left(\frac{a^2}{4} + 4a^2\right) = \frac{51}{40}ma^2$$
>
> **Demi-sphère** ($m/2$) : en son centre de base $B$, $\Gamma_2 = A_2^B = \frac25\frac m2 a^2 = \frac15 ma^2$. Son centre $C_2$ est à $\frac{3a}{8}$ de $B$ et à $\frac{19a}{8}$ de $O$.
>
> Transport $B \to C_2 \to O$ (on passe **par $C_2$**) :
> $$A_2^O = \frac15ma^2 - \frac m2\left(\frac{3a}{8}\right)^2 + \frac m2\left(\frac{19a}{8}\right)^2 = \frac15ma^2 + \frac m2\cdot\frac{361 - 9}{64}a^2 = \frac{59}{20}ma^2$$
>
> **Total** (même point $O$, même base) :
> $$\Gamma = \frac{3}{20} + \frac{4}{20} = \boxed{\frac{7}{20}ma^2} \qquad A = \frac{51}{40} + \frac{118}{40} = \boxed{\frac{169}{40}ma^2}$$

> [!example]- Correction B.v : tenseur central
> $C$ est sur l'axe : $\Gamma$ ne change pas, et $A$ perd $mh^2$.
> $$A_C = \frac{169}{40}ma^2 - m\left(\frac{31a}{16}\right)^2 = \frac{5408 - 4805}{1280}ma^2 = \boxed{\frac{603}{1280}ma^2 \approx 0{,}471\,ma^2}$$
> $$\mathbf J_C = \frac{603}{1280}ma^2\,\mathbf I + \left(\frac{7}{20} - \frac{603}{1280}\right)ma^2\,\mathbf e\mathbf e$$
>
> **Contrôle par une autre voie** : somme des tenseurs centraux des parties, transportés en $C$.
> - Cône : $A_{C_1} = \frac{51}{40} - \frac m2\left(\frac{3a}{2}\right)^2 \to \frac{3}{20}ma^2$, à $\frac{7a}{16}$ de $C$.
> - Demi-sphère : $A_{C_2} = \frac{83}{320}\cdot\frac m2 a^2 = \frac{83}{640}ma^2$ (résultat de l'exercice précédent !), à $\frac{7a}{16}$ de $C$.
> $$A_C = \frac{3}{20} + \frac{83}{640} + 2\cdot\frac m2\left(\frac{7}{16}\right)^2 = \frac{192 + 166 + 245}{1280} = \frac{603}{1280} \checkmark$$

---

## Ce que l'exercice entraîne

| Compétence | Où |
|---|---|
| Guldin (et ses conditions) | A.i |
| Superposition avec un trou | A.ii, B.iii |
| Symétries ⇒ axes principaux | A.iv, B.i |
| Huygens **en passant par C** | A.v, A.vii, B.iv |
| Changement d'axe $\mathbf e\cdot\mathbf J\cdot\mathbf e$ | A.vi |
| Forme tensorielle de révolution | B.i |
| Contrôles (plan : $J_z = J_x + J_y$, seconde voie) | A.v, B.v |
