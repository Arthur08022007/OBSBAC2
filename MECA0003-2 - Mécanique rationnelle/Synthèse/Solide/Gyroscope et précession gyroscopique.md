# Gyroscope et précession gyroscopique

## Gyroscope et rigidité gyroscopique

On appelle **gyroscope** un solide de révolution mobile autour d'un point de son axe et en rotation très rapide autour de cet axe. C'est une [[Toupie]] forte à rotation rapide.

**Rigidité gyroscopique** : un solide qui tourne très vite autour d'un axe de symétrie « résiste » aux sollicitations extérieures. Son axe garde sa direction.

Application (question de théorie) : **pourquoi une pierre plate pour faire des ricochets ?** Une pierre plate a un grand moment d'inertie autour de son quasi-axe de révolution. Lancée en rotation, elle garde cet axe vertical par rigidité gyroscopique. La pierre reste horizontale, la surface de contact avec l'eau est maximale, et la portance aussi.

## Précession gyroscopique (effet gyroscopique)

Mouvement de précession d'un solide de révolution en rotation rapide autour de son axe, quand on lui applique un couple extérieur $\mathbf C$ indépendant de la vitesse de rotation. **Au lieu de basculer dans la direction du couple, le solide se met à tourner de façon à aligner son axe de symétrie avec la direction du couple appliqué.** Au premier ordre, la vitesse de précession $\dot\varphi\,\mathbf e_z$ vérifie :

$$\mathbf C = \Gamma\,\dot\varphi\,\mathbf e_z\wedge\dot\psi\,\mathbf e$$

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

$$\mathbf M_C = \dot\varphi\left[\Gamma\dot\psi + (\Gamma - A)\,\dot\varphi\cos\theta\right]\mathbf e_z\wedge\mathbf e$$

perpendiculaire à la fois à l'axe du gyroscope et à l'axe de précession. Pour un gyroscope rapide, $\Gamma\dot\psi\gg(\Gamma - A)\dot\varphi\cos\theta$, et on retrouve $\mathbf M_C\approx\Gamma\,\dot\varphi\,\mathbf e_z\wedge\dot\psi\,\mathbf e$.

## Compléments

- **Couple de réaction gyroscopique** : un gyroscope auquel on impose une rotation d'axe différente de son axe propre exerce sur ses supports un couple opposé à celui qu'on lui applique.
- **Précession terrestre** : la Terre, aplatie et inclinée, subit un couple de marée qui fait précesser son axe en environ 26 000 ans.

Voir aussi [[Mouvement d'Euler-Poinsot]] (précession sans couple d'un solide de révolution).
