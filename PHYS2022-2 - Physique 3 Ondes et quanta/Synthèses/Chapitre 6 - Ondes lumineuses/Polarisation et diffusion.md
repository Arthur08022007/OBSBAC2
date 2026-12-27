# Polarisation et diffusion

Retour à [[PHYS2022-2 - Physique 3 Ondes et quanta]] · précédent : [[Interférences et diffraction]] · suivant : [[Relativité]]

La polarisation prouve que la lumière est une onde **transverse** : une onde longitudinale ne peut pas être polarisée.

## Lumière polarisée

- **Polarisée linéairement** : $\vec E$ garde une direction fixe, perpendiculaire à la propagation.
- **Non polarisée** : toutes les directions transverses, au hasard (Soleil, lampe).

Un **Polaroid** (Land, 1932) contient de longues chaînes moléculaires alignées. Elles absorbent $\vec E$ parallèle aux chaînes : l'**axe de transmission est perpendiculaire** aux chaînes.

## Loi de Malus

![[phys3-malus.svg|760]]

Le filtre ne laisse passer que la composante $E_0\cos\theta$ ; l'intensité va comme le carré :

$$\boxed{I=I_0\cos^2\theta}$$

$\theta$ est l'angle entre la polarisation incidente et l'axe du filtre. Pour une lumière **non polarisée**, la moyenne de $\cos^2$ donne $I=I_0/2$.

> [!warning] Coquille dans le corrigé
> Le corrigé manuscrit de janvier 2025 écrit $I=I_0^2\cos^2\theta$ dans un schéma. La bonne expression est $I_0\cos^2\theta$ (slides et formulaire).

## Polarisation par diffusion

La lumière incidente fait osciller les électrons des molécules de l'air, qui réémettent comme de petites antennes. Or une charge n'émet rien dans l'axe de son accélération et le $\vec E$ émis est perpendiculaire à la direction d'observation, dans le plan qu'elle forme avec l'oscillation : voir [[Énergie et rayonnement électromagnétiques#Direction du champ émis]].

![[phys3-ciel-polarise.svg|740]]

Observée **à 90°** de la direction du Soleil, la lumière diffusée ne garde qu'une seule direction de $\vec E$ : elle est polarisée.

### Exemple résolu - le ciel sombre au zénith (janv. 2025)

*Photo prise avec un filtre polarisant, Soleil bas : pourquoi le zénith est-il plus sombre ?*

1. La lumière du ciel vient du Soleil par **diffusion** sur $\mathrm{N_2}$ et $\mathrm{O_2}$.
2. Au zénith, l'angle de diffusion est voisin de 90° : la lumière est (partiellement) **polarisée**.
3. Le filtre la réduit selon **Malus**, en $\cos^2\theta$ ; elle est la plus atténuée quand l'axe est croisé avec la polarisation.
4. Ailleurs, la lumière est peu polarisée et l'atténuation est moindre.

## Diffusion de Rayleigh

Pour des particules petites devant $\lambda$ :

$$\boxed{I\propto f^4\propto\frac1{\lambda^4}}$$

Entre 400 et 700 nm, le rapport est $(700/400)^4\approx9{,}4$ : le bleu diffuse environ dix fois plus que le rouge.

- **Ciel bleu** : on voit la lumière diffusée.
- **Soleil couchant rouge** : la lumière directe traverse beaucoup d'air et a perdu son bleu.
- **Nuages blancs** : les gouttes ne sont plus petites devant $\lambda$ ; la diffusion de **Mie** dépend peu de $\lambda$.

## Où relire

- polarisation : [[PHYS2022-2_Nguyen_2627_06.pdf#page=26|slide 6-26]] ; Polaroid : [[PHYS2022-2_Nguyen_2627_06.pdf#page=27|slide 6-27]] ; Malus : [[PHYS2022-2_Nguyen_2627_06.pdf#page=28|slide 6-28]] ; diffusion : [[PHYS2022-2_Nguyen_2627_06.pdf#page=29|slide 6-29]] ; Rayleigh, Mie : [[PHYS2022-2_Nguyen_2627_06.pdf#page=30|slide 6-30]]
- corrigé officiel : [[Janvier 2025 Solutions-types.pdf#page=9|p. 9]]
