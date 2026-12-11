# Algo - Mouvement libre du point

Point qui n'est guidé par rien : chute, projectile, milieu résistif, particule chargée. Aucune force de liaison. Source : TP 1, et la Q2 de janvier 2025 (glaçon, voir [[Algo - Système à masse variable]]). Cours : [[Chute libre et projectile]].

## Algorithme

1. **Bilan des forces** : poids $m\mathbf g$, résistance ($-k\dot{\mathbf s}$ ou $-k\Vert\dot{\mathbf s}\Vert\dot{\mathbf s}$), Lorentz $q(\mathbf E + \dot{\mathbf s}\wedge\mathbf B)$.
2. **Newton vectoriel** : $m\ddot{\mathbf s} = \sum\mathbf F$. Diviser par $m$.
3. **Placer l'origine et les axes** pour simplifier les conditions initiales (origine au point de départ ou au sol, $\mathbf e_z$ vers le haut).
4. **L'équation est-elle linéaire à coefficients constants ?**
   - Oui : l'intégrer **vectoriellement**. Second membre constant : intégrer deux fois, constantes vectorielles $\mathbf C_1 = \dot{\mathbf s}_0$, $\mathbf C_2 = \mathbf s_0$. Sinon : $\mathbf s = \mathbf s_H + \mathbf s_P$ (polynôme caractéristique, puis solution particulière de la forme du second membre, multipliée par $t$ si elle est déjà solution homogène).
   - Non, avec un terme en $\dot z^2$ : $\ddot z = \frac12\frac{d}{dz}(\dot z^2)$, puis EDO linéaire en $v^2(z)$.
5. **Projeter** sur les axes seulement à la fin, pour répondre.
6. **Répondre** aux questions classiques :
   - trajectoire : éliminer $t$ entre les composantes ;
   - temps de vol : $z(\tau) = 0$, racine positive ;
   - hauteur maximale : $\dot z = 0$ ;
   - portée : $x(\tau)$ ;
   - vitesse limite : $\ddot{\mathbf s} = 0$ dans l'équation.
7. **Vérifier** dimensions, signe, et le cas limite sans frottement ($k\to 0$).

## Exemple (TP 1) : chute avec résistance linéaire

$m\ddot{\mathbf s} = m\mathbf g - k\dot{\mathbf s}$, lâché au repos à la hauteur $h$. Racines $0$ et $-k/m$ :

$$\dot{\mathbf s} = \frac{m\mathbf g}{k}\left(1 - e^{-kt/m}\right), \qquad \mathbf s = h\,\mathbf e_z + \frac{m\mathbf g}{k}\,t - \frac{m^2\mathbf g}{k^2}\left(1 - e^{-kt/m}\right)$$

Vitesse limite $m\mathbf g/k$. Contrôle : un développement pour $k\to 0$ redonne $\frac12\mathbf g t^2$.

## Particule chargée (TP 1)

$m\ddot{\mathbf s} = q(\mathbf E + \dot{\mathbf s}\wedge\mathbf B)$. La force magnétique ne travaille pas ($\dot{\mathbf s}\cdot(\dot{\mathbf s}\wedge\mathbf B) = 0$) : avec $\mathbf E = 0$, $\Vert\dot{\mathbf s}\Vert$ est constante. On projette sur $\mathbf B = B\mathbf e_z$ (mouvement uniforme selon $z$) et dans le plan perpendiculaire (rotation à la pulsation $\omega = qB/m$) : trajectoire en hélice. Astuce : poser $u = \dot x + i\dot y$, d'où $\dot u = -i\omega u$.

## Pièges

- Confondre **loi du mouvement** $\mathbf s(t)$ et **trajectoire** (relation entre coordonnées).
- Fixer les constantes vectorielles avant de projeter évite les erreurs de signe.
- Garder la racine positive pour un temps.
