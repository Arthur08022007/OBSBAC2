# Algo - Solide qui roule sur un profil fixe

Disque, cylindre ou sphère qui roule sans glisser sur un plan incliné, sur ou dans un cylindre fixe, sur un rail circulaire. Sorti en août 2023 (crayon sur un cylindre), août 2024 (disque retenu par un ressort sur un plan incliné), janvier 2025 (mobile sur un rail en quart de cercle). Source : TP 9 (sphère sur sphère fixe). Suit le [[Algo - Squelette d'une Q3 solide]].

## Algorithme

1. **1 ddl** : 3 − contact − RSG. Coordonnées : position de $C$ ($x$, ou angle $\theta$ de $OC$) et rotation propre $\varphi$.
2. **Position de $C$** :
   - sur un plan : $\mathbf s_C = x\,\mathbf E_x$ (axe le long du plan) ;
   - sur l'extérieur d'un cylindre de rayon $R$ : $\mathbf s_C = (R + a)\,\mathbf e_r$ ;
   - à l'intérieur d'un rail de rayon $R$ : $\mathbf s_C = (R - a)\,\mathbf e_r$.
3. **RSG** : $\dot{\mathbf s}_K = \dot{\mathbf s}_C + \dot\varphi\,\mathbf E_z\wedge\overrightarrow{CK} = 0$.
   - plan : $\dot x + a\dot\varphi = 0$ ;
   - extérieur : $(R + a)\dot\theta - a\dot\varphi = 0$ ;
   - intérieur : $(R - a)\dot\theta + a\dot\varphi = 0$.
   Les signes dépendent des sens choisis : refaire le produit vectoriel à chaque fois.
4. **Forces** : $m\mathbf g$ ; $\mathbf R = N\,\mathbf n + T\,\mathbf t$ en $K$ ; éventuellement ressort $-kx\,\mathbf E_x$ (appliqué en $C$, conservatif) ou force imposée.
5. **Th. I** projeté sur $\mathbf t$ et $\mathbf n$ ; **Th. II en $C$** : $J_C\ddot\varphi = \pm aT$.
6. **Éliminer $T$ et $\varphi$** : du Th. II et du RSG, $T$ en fonction de $\ddot x$ ou $\ddot\theta$ ; dans le Th. I tangentiel, on obtient l'équation du mouvement. Pour $J_C = \kappa ma^2$ sur un plan incliné : $\ddot x = \dfrac{g\sin\alpha}{1 + \kappa}$.
7. **Intégrale première** : multiplier par $\dot\theta$ et intégrer (ou Th. III directement, l'énergie étant conservée en RSG sur un support fixe). Constante par les conditions initiales.
8. **Réactions en fonction de la position** : $N(\theta)$ par le Th. I normal en y injectant $\dot\theta^2$ ; $T(\theta)$ par le Th. II.
9. **Validité** : RSG tant que $\vert T\vert\le\mu\vert N\vert$, contact tant que $N\ge 0$. L'angle de glissement $\theta^*$ vérifie $\vert T\vert = \mu\vert N\vert$.

## Exemple : crayon sur un cylindre fixe (août 2023)

Crayon de rayon $a$, $J_C = \alpha ma^2$, lâché au sommet d'un cylindre de rayon $R$. RSG $(R + a)\dot\theta = a\dot\varphi$. Th. II : $\alpha ma\ddot\varphi = -T$.

- Équation : $\ddot\theta = \dfrac{g\sin\theta}{(R + a)(1 + \alpha)}$, puis $\dot\theta^2 = \dfrac{2g(1 - \cos\theta)}{(R + a)(1 + \alpha)}$.
- $T = -\dfrac{\alpha}{1+\alpha}mg\sin\theta$, $N = \dfrac{mg}{1 + \alpha}\left[(3 + \alpha)\cos\theta - 2\right]$.
- Glissement en $\theta^*$ : $\alpha\vert\sin\theta^*\vert = \mu\,\vert(3 + \alpha)\cos\theta^* - 2\vert$. Indépendant de $R$ et $a$, dépend de la répartition de masse $\alpha$.
- Le crayon ne peut pas décoller en roulant sans glisser : $N = 0$ violerait $\vert T\vert\le\mu\vert N\vert$ avant.

## Exemple : disque et ressort sur un plan incliné (août 2024)

$J_C = \frac12ma^2$, ressort à sa longueur naturelle au départ, lâché au repos. $T = -\frac m2\ddot x$, d'où $\frac32m\ddot x = mg\sin\alpha - kx$ et

$$x(t) = \frac{mg\sin\alpha}{k}\left(1 - \cos\sqrt{\frac{2k}{3m}}\,t\right)$$

$\vert T\vert$ est maximal au départ : RSG pour toujours si $\tan\alpha\le 3\mu$, glissement immédiat sinon. Il faut vérifier la condition **sur toute la phase**, puisque $T$ varie avec le ressort.

## Exemple : mobile sur un rail en quart de cercle (janvier 2025, phase 1)

$\mathbf s_C = (R - a)\mathbf e_r$, $J_C = kma^2$, lâché à $\theta_0$. Énergie : $\frac12(1 + k)(R - a)^2\dot\theta^2 = g(R - a)(\sin\theta - \sin\theta_0)$. En bas : $v^* = \sqrt{\dfrac{2g(R - a)(1 - \sin\theta_0)}{1 + k}}$ et $\omega^* = -v^*/a$. La suite est dans [[Algo - Roulement avec glissement et changement de régime]].

## Pièges

- Le facteur $1 + \kappa$ (ou $1 + \alpha$, $1 + k$) traduit l'énergie stockée dans la rotation : un solide qui roule est plus lent qu'un point qui glisse.
- $J_C = \alpha ma^2$ avec $\alpha < 1$ : toute la masse est à au plus $a$ de l'axe.
- Ne pas imposer $\vert T\vert = \mu N$ au départ : c'est une conséquence à vérifier.
