# Gyroscope et précession gyroscopique

> **Chapitre 6** · Livre § 6.5, p. 305 · Slides [[Slides_XI_2020.pdf#page=2|XI (2020), p. 2-8]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=195|syllabus p. 195]] · [[Chapitre 6 - Mouvement des solides dans l'espace|retour au chapitre]]

## Gyroscope et rigidité gyroscopique

On appelle **gyroscope** un solide de révolution mobile autour d'un point de son axe et en rotation très rapide autour de cet axe. C'est une [[Toupie]] forte à rotation rapide. Pendant $\Delta t$, $\mathbf H_C$ ne varie que de $\mathbf M_C\,\Delta t$ : si $\mathbf H_C\approx\Gamma\boldsymbol\omega$ est très grand, sa direction change à peine.

**Rigidité gyroscopique** : un solide qui tourne très vite autour d'un axe de symétrie « résiste » aux sollicitations extérieures. Son axe garde sa direction.

Application (question de théorie) : **pourquoi une pierre plate pour faire des ricochets ?** Une pierre plate a un grand moment d'inertie autour de son quasi-axe de révolution. Lancée en rotation, elle garde cet axe vertical par rigidité gyroscopique. La pierre reste horizontale, la surface de contact avec l'eau est maximale, et la portance aussi.

## Précession gyroscopique (effet gyroscopique)

Mouvement de précession d'un solide de révolution en rotation rapide autour de son axe, quand on lui applique un couple extérieur $\mathbf C^{ext}$ indépendant de la vitesse de rotation. **Au lieu de basculer dans la direction du couple, le solide se met à tourner de façon à aligner son axe de symétrie avec la direction du couple appliqué.** Au premier ordre, la vitesse de précession $\dot\varphi\,\mathbf e_z$ vérifie :

$$\mathbf C^{ext}\approx\Gamma\,\dot\varphi\,\mathbf e_z\wedge\dot\psi\,\mathbf e$$

$\Gamma$ est le moment d'inertie autour de l'axe de révolution, $\mathbf e$ le vecteur unitaire de cet axe, et $\dot\psi\gg\dot\varphi$ la vitesse de rotation propre.

## Précession uniforme

Le gyroscope est en **précession uniforme** quand son axe garde une inclinaison constante par rapport à une direction fixe et tourne à vitesse angulaire constante autour d'elle :

$$\theta = \text{cte}, \qquad \dot\varphi = \text{cte}, \qquad \dot\psi = \text{cte}$$

### Couple à appliquer (démonstration demandée à l'examen)

En précession uniforme, $\boldsymbol\omega = \dot\varphi\,\mathbf e_z + \dot\psi\,\mathbf e$ avec $\dot\varphi$, $\dot\psi$ constants. Le tenseur central est $\mathbf J_C = A\,\mathbf I + (\Gamma - A)\,\mathbf e\mathbf e$ (voir [[Tenseur d'inertie]]).

$$\mathbf H_C = \mathbf J_C\cdot\boldsymbol\omega = A\,\boldsymbol\omega + (\Gamma - A)(\dot\psi + \dot\varphi\cos\theta)\,\mathbf e$$

Comme $\dot{\mathbf e} = \boldsymbol\omega\wedge\mathbf e = \dot\varphi\,\mathbf e_z\wedge\mathbf e$ et $\dot{\boldsymbol\omega} = \dot\psi\,\dot{\mathbf e}$ :

$$\dot{\mathbf H}_C = A\dot\psi\,\dot{\mathbf e} + (\Gamma - A)(\dot\psi + \dot\varphi\cos\theta)\,\dot{\mathbf e} = \left[\Gamma\dot\psi + (\Gamma - A)\,\dot\varphi\cos\theta\right]\dot\varphi\;\mathbf e_z\wedge\mathbf e$$

Par le [[Théorème II - moment cinétique]] en $C$, il faut appliquer le couple :

$$\mathbf C^{ext} = \mathbf M_C = \dot\varphi\left[\Gamma\dot\psi + (\Gamma - A)\,\dot\varphi\cos\theta\right]\mathbf e_z\wedge\mathbf e$$

perpendiculaire à la fois à l'axe du gyroscope et à l'axe de précession. Pour un gyroscope rapide, $\Gamma\dot\psi\gg(\Gamma - A)\dot\varphi\cos\theta$, et on retrouve $\mathbf C^{ext}\approx\Gamma\,\dot\varphi\,\mathbf e_z\wedge\dot\psi\,\mathbf e$.

## Couple de réaction gyroscopique

Si on **force** la précession d'un solide en rotation rapide, tout se passe comme si le support subissait un couple opposé au couple appliqué, qui tend à aligner l'axe de rotation avec l'axe de précession :

$$\mathbf C_R = -\Gamma\,\dot\varphi\,\mathbf e_z\wedge\dot\psi\,\mathbf e$$

**Vélo en virage** : tourner à gauche est une précession d'axe vertical pour les deux roues, donc $\mathbf C_R = -2\Gamma\,\dot\varphi\,\mathbf e_z\wedge\dot\psi\,\mathbf e$. Ce couple tend à faire basculer le cycliste vers l'extérieur du virage, en plus de la force centrifuge.

## Applications

- **Rigidité gyroscopique** : balle d'un canon rayé, stabilisation des navires, ricochets, stabilisation des satellites par spin.
- **Suspension de Cardan** : quel que soit le mouvement du cadre, le rotor garde une direction constante, qui sert de référence (horizon artificiel).
- **Roues de réaction** (stabilisation 3 axes) : les perturbations sont transférées à des roues entraînées par des moteurs.
- **Précession des équinoxes** : le couple exercé par le Soleil sur la Terre aplatie fait précesser son axe en 25 760 ans.

Voir aussi [[Mouvement d'Euler-Poinsot]] (précession sans couple d'un solide de révolution).
