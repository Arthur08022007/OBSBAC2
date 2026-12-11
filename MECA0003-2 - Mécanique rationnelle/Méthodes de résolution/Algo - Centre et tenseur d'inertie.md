# Algo - Centre et tenseur d'inertie

Calcul de $C$ et de $\mathbf J$, souvent la première étape d'une Q3, ou une question d'équilibrage. Source : TP 7, janvier 2023 (équilibrage d'un rotor). Cours : [[Centre d'inertie]], [[Tenseur d'inertie]].

## Algorithme : centre d'inertie

1. **Décrire le solide** : forme, dimensions, masse, homogène ou non, courbe / surface / volume ($dm = \rho\,dL$, $\rho\,dA$ ou $\rho\,dV$).
2. **Symétries** : $C$ est sur chaque plan ou axe de symétrie matérielle. Deux symétries suffisent souvent.
3. **Le solide est-il un assemblage ?** Superposition depuis une même origine : $m\mathbf c = \sum m_i\mathbf c_i$. Pour un trou : $m = m_1 - m_2$, $m\mathbf c = m_1\mathbf c_1 - m_2\mathbf c_2$ (le centre se décale du côté opposé au trou).
4. **Courbe ou surface plane, et volume ou aire de révolution connus ?** Guldin : $r_C = \Sigma/(2\pi L)$ ou $r_C = V/(2\pi\Sigma)$.
5. **Sinon, intégrer** $m\mathbf c = \int\mathbf s\,dm$ dans les coordonnées adaptées (polaires $dA = r\,dr\,d\theta$, cylindriques $dV = r\,dr\,d\theta\,dz$).
6. **Contrôle** : cas limites (arc complet : $C$ au centre ; $\alpha\to 0$ : $C$ sur l'arc).

## Algorithme : tenseur d'inertie

1. **Choisir le point** : $C$, ou un point fixe du solide.
2. **Choisir les axes** : principaux (axes de symétrie) et liés au solide, pour que $\mathbf J$ soit diagonal et constant.
3. **Calculer les moments utiles seulement** : en mouvement plan, seul $J_{zz}$ autour de l'axe perpendiculaire au plan est nécessaire.
4. **Réutiliser** : tenseurs usuels (disque $\frac{mR^2}4(\mathbf I + \mathbf e_3\mathbf e_3)$, sphère $\frac25mR^2\mathbf I$, tige $\frac{ma^2}{12}$…), symétrie de révolution $\mathbf J = A\mathbf I + (\Gamma - A)\mathbf e\mathbf e$, solide plan $J_z = J_x + J_y$.
5. **Transporter** : $\mathbf J_O = \mathbf J_C + m(c^2\mathbf I - \mathbf c\mathbf c)$, ou pour un axe $J = J_C + md^2$. Le transport se fait **depuis $C$**, jamais entre deux points quelconques.
6. **Assembler** : additionner les tenseurs des parties, calculés **au même point** et dans la **même base**.
7. **Sinon, intégrer** la définition $\int(s^2\mathbf I - \mathbf s\mathbf s)\,dm$, en cylindriques même pour une sphère.
8. **Contrôle** : $[J] = ML^2$, et $J\le m\,d_{\max}^2$ (d'où $\alpha < 1$ pour $J_C = \alpha ma^2$, question d'août 2023).

## Exemple : équilibrage d'un rotor (janvier 2023)

Quatre masses $m$ à $\pi/2$ sur un cercle de rayon $R$ dans le plan $z = 0$ ; celle en $(-R, 0)$ s'use à $\alpha m$. On ajoute $\mu$ sur le cercle de rayon $R/2$.

- **Statique** ($C$ sur l'axe) : $-mR + \alpha mR + \mu x_\mu = 0$ et $\mu y_\mu = 0$. Donc $y_\mu = 0$, $x_\mu = R/2$, $\mu = 2(1-\alpha)m$.
- **Dynamique** ($J_{xz} = J_{yz} = 0$) : toutes les masses sont à $z = 0$, c'est automatique.

Voir [[Équilibrage des systèmes tournants]].

## Pièges

- Le moment d'inertie qui intervient dans le théorème II est celui **autour de l'axe de rotation**, pas autour d'un axe quelconque.
- Pour une surface ou une courbe, $\rho$ est une masse surfacique ou linéique.
- Ne pas confondre cerceau ($mR^2$ autour de l'axe) et disque ($\frac12mR^2$).
