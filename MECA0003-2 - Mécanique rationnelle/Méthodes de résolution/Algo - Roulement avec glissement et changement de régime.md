# Algo - Roulement avec glissement et changement de régime

On ne sait pas d'avance si le solide glisse. Sorti en janvier 2025 (mobile qui arrive sur un plan en glissant, puis se met à rouler), et comme vérification dans presque toutes les Q3. Source : TP 10 (course entre un disque et un cerceau). Cours : [[Roulement sans glissement]], [[Loi de frottement]], [[Boule de bowling]].

## Les équations communes

En contact maintenu, trois équations valent dans les deux régimes : Th. I tangentiel, Th. I normal, Th. II en $C$. Il manque une 4e équation, qui dépend du régime.

| | Roulement sans glissement | Roulement avec glissement |
| --- | --- | --- |
| 4e équation | $\mathbf v_K = 0$ (condition cinématique) | $\mathbf T = -\mu\vert N\vert\,\mathbf v_K/\Vert\mathbf v_K\Vert$ |
| Test de validité | $\vert T\vert\le\mu_s N$ avec $T$, $N$ calculés | $\mathbf v_K$ calculée garde le signe supposé |
| Si le test échoue | glissement | le glissement s'arrête quand $\mathbf v_K = 0$ |

## Algorithme

1. **Calculer la vitesse de glissement initiale** $\mathbf v_K(0) = \dot{\mathbf s}_C + \boldsymbol\omega\wedge\overrightarrow{CK}$ avec les vitesses initiales.
2. **Si $\mathbf v_K(0)\neq 0$** : glissement. Son signe donne le sens de $T$ : $T = -\mu N\,\mathrm{sgn}(v_K)$.
3. **Si $\mathbf v_K(0) = 0$** : supposer le RSG, résoudre, calculer $T$ et $N$, tester $\vert T\vert\le\mu_s N$ **sur toute la phase**. Si l'inégalité tombe en défaut à un instant, une phase de glissement commence là.
4. **Phase de glissement** : $T$ connu, donc Th. I et Th. II s'intègrent séparément ; $\dot x(t)$ et $\dot\varphi(t)$ sont souvent affines en $t$.
5. **Fin du glissement** : premier instant $t_e$ où $v_K(t_e) = 0$.
6. **Nouvelle phase en RSG** : remplacer la loi de frottement par la condition cinématique, recalculer $T$, $N$, vérifier $\vert T\vert\le\mu_s N$. Raccorder position et vitesses.

## Exemple : mobile qui tombe sur un plan rugueux (janvier 2025, phase 2)

Le mobile arrive avec $v^*$ et $\omega^* = -v^*/a$ (il roulait sur des cylindres de rayon $a$), mais touche le plan par un cylindre de rayon $3a$. $J_C = kma^2$.

- $v_K = \dot x + 3a\dot\varphi = v^* - 3v^* = -2v^*\neq 0$ : **glissement**, $T = +\mu mg$.
- $m\ddot x = \mu mg$ donne $\dot x = v^* + \mu gt$ ; $kma\ddot\varphi = 3T$ donne $\dot\varphi = \omega^* + \frac{3\mu g}{ka}t$.
- $v_K = 0$ en $t_e = -\dfrac{v^* + 3a\omega^*}{\mu g(1 + 9/k)} = \dfrac{2v^*}{\mu g(1 + 9/k)}$.
- Ensuite RSG : $\ddot x = 0$, $T = 0\le\mu N$, vitesse constante $v_e = v^* + \dfrac{2v^*}{1 + 9/k} > v^*$.

## Exemple : disque contre cerceau sur un plan incliné (TP 10)

Avec $\kappa = J_C/(MA^2)$ (disque $\frac12$, cerceau $1$), départ au repos :

- RSG : $\ddot x = \dfrac{g\sin\alpha}{1 + \kappa}$, valable si $\tan\alpha\le\mu_s(1 + 1/\kappa)$ ;
- sinon glissement : $\ddot x = g(\sin\alpha - \mu\cos\alpha)$.

En RSG, le disque ($\kappa$ plus petit) arrive en premier. Ici aucun changement de régime n'a lieu en cours de descente : les réactions sont constantes.

## Pièges

- L'annulation de la vitesse de glissement ne garantit pas l'adhérence : il faut refaire le test $\vert T\vert\le\mu_s N$.
- $\mu_s$ (statique) pour le test d'adhérence, $\mu$ (dynamique) dans la loi de glissement.
- Avec un ressort ou un support mobile, $T$ et $N$ varient : vérifier sur toute la phase, pas seulement à $t = 0$.
