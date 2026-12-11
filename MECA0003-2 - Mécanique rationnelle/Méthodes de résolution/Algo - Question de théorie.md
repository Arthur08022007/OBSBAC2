# Algo - Question de théorie (Q1)

La Q1 vaut un tiers de l'examen et le corrigé dit toujours « voir livre de référence ». Elle se prépare par cœur, mais elle se rédige avec une méthode fixe. Liste des questions et notes de cours : [[Questions de théorie]].

## Algorithme

1. **Repérer le type de demande** dans le verbe de l'énoncé :
   - « Définissez », « Exprimez en français » : une phrase de définition, mot pour mot celle du livre.
   - « Exprimez », « Justifiez la forme » : une formule et l'argument qui la justifie (symétrie, définition).
   - « Établissez », « Démontrez », « Montrez » : une démonstration complète, depuis un théorème général.
   - « Donnez les dimensions » : analyse dimensionnelle avec justification.
2. **Poser le cadre** avant toute formule : système, repère (inertiel ? centré en $O$ fixe ou en $C$ ?), forces en jeu.
3. **Partir du théorème général** adapté, jamais du résultat :
   - rotation d'un solide : [[Théorème II - moment cinétique]] en $C$ ou en $O$ fixe, avec $\mathbf H = \mathbf J\cdot\boldsymbol\omega$ ;
   - énergie : [[Théorème III - énergie cinétique]] ;
   - forces intérieures : principe d'action-réaction.
4. **Dériver dans les bons axes** : formule de Poisson $\dot{\mathbf u} = \delta\mathbf u/\delta t + \boldsymbol\omega\wedge\mathbf u$ dès qu'un vecteur est lié au solide.
5. **Projeter** sur l'axe qui fait apparaître la conclusion (axe de symétrie $\mathbf e$, verticale $\mathbf e_z$, axes principaux).
6. **Conclure en une phrase** et donner la signification physique (« conservation du spin », « couple perpendiculaire à l'axe et à l'axe de précession »…).

## Questions sorties de 2023 à 2026

| Session | Question | Note |
| --- | --- | --- |
| Janvier 2023 | Résultante, moment et puissance des forces de cohésion d'un solide ; équilibrage statique et dynamique d'un rotor à 4 masses | voir plus bas ; [[Équilibrage des systèmes tournants]], [[Algo - Centre et tenseur d'inertie]] |
| Août 2023 | Dimensions ($\mathbf J_C$, $\mu$, $\beta$, vitesse de rotation relative) ; toupie : forme de $\mathbf J_O$, $\boldsymbol\omega$, conservation du spin | [[Analyse dimensionnelle et théorème Pi]], [[Toupie]] |
| Janvier 2024 | $\mathbf H_C = \mathbf J_C\cdot\boldsymbol\omega$ ; axes et moments principaux centraux | [[Théorème C]], [[Tenseur d'inertie]] |
| Août 2024 | Gyroscope : angles d'Euler, précession uniforme, forme de $\mathbf J_C$, couple de précession uniforme | [[Gyroscope et précession gyroscopique]] |
| Janvier 2025 | Équations d'Euler : énoncé, démonstration, $\Vert\boldsymbol\omega\Vert$ constant pour un solide de révolution sous pesanteur | [[Équations d'Euler]] |
| Août 2025 | Toupie : $\mathbf J_O$ sans autre vecteur que $\mathbf e$, théorème II en $O$, deux intégrales premières sans coordonnées | [[Toupie]] |
| Janvier 2026 | Solide de révolution sous pesanteur : ddl, $\mathbf M_C = 0$, intégrales premières, inclinaison constante de l'axe, axe fixe | [[Mouvement d'Euler-Poinsot]] |
| Août 2026 | Gyroscope : angles d'Euler, couple de précession uniforme, gyroscope suspendu par une corde (couverture du livre) | [[Gyroscope et précession gyroscopique]] |

La toupie et le gyroscope sont tombés 4 fois sur 8 : c'est la priorité.

## Trois démonstrations qui reviennent

**Forces de cohésion d'un solide (janvier 2023).** Elles vont par paires égales et opposées, portées par la droite qui joint les deux points. Donc résultante nulle et moment résultant nul. Leur puissance : pour une paire, $\mathbf F\cdot(\dot{\mathbf s}_i - \dot{\mathbf s}_j)$, et dans un solide $\dot{\mathbf s}_i - \dot{\mathbf s}_j = \boldsymbol\omega\wedge(\mathbf s_i - \mathbf s_j)$ est perpendiculaire à $\mathbf s_i - \mathbf s_j$, donc à $\mathbf F$ : puissance nulle. Conclusion : elles n'interviennent dans aucun des trois théorèmes.

**$\Vert\boldsymbol\omega\Vert$ constant, solide de révolution sous pesanteur (janvier 2025, janvier 2026).** La pesanteur agit en $C$ : $\mathbf M_C = 0$. Avec $J_1 = J_2 = A$, la 3e équation d'Euler donne $\Gamma\dot\omega_3 = 0$ : le spin est constant. Les deux premières, multipliées par $\omega_1$ et $\omega_2$ et additionnées, donnent $\frac{d}{dt}(\omega_1^2 + \omega_2^2) = 0$. Donc $\Vert\boldsymbol\omega\Vert$ est constant. Avec $\mathbf H_C$ constant (intégrale première vectorielle) et $\mathbf e\cdot\mathbf H_C = \Gamma\omega_3$ constant, l'axe garde une inclinaison constante par rapport à $\mathbf H_C$. Il garde une direction fixe si $\mathbf H_C\parallel\mathbf e$, c'est-à-dire si la rotation initiale se fait autour de l'axe de symétrie.

**Gyroscope suspendu par une corde (août 2026).** Le poids et la tension forment un couple horizontal, perpendiculaire à l'axe. Au lieu de tomber, l'axe précesse dans le plan horizontal autour de la corde, avec $\dot\varphi\approx mgd/(\Gamma\dot\psi)$ (de $\mathbf M_C\approx\Gamma\dot\varphi\,\mathbf e_z\wedge\dot\psi\,\mathbf e$, avec $d$ la distance du point d'attache au centre d'inertie).

## Pièges

- Ne jamais commencer par le résultat à démontrer.
- Pour la dimension d'un coefficient de loi ($\beta$ dans $m_0e^{-\beta t}$), l'exposant est sans dimension : $[\beta] = T^{-1}$. $\mu$ est sans dimension. $[\mathbf J] = ML^2$.
- Une définition doit contenir les hypothèses : « autour de son centre d'inertie », « axes parallèles à des axes inertiels », « rotation rapide ».
