# Équilibrage des systèmes tournants

Un solide tourne autour d'un axe fixe (une roue, un rotor). S'il est mal équilibré, ses paliers subissent des forces et des moments qui tournent avec lui, et qui croissent avec la vitesse de rotation. On corrige avec des masselottes.

## Définitions (question de théorie)

- **Équilibrage statique** : veiller à ce que le **centre d'inertie** du système soit **sur l'axe de rotation**.
- **Équilibrage dynamique** : veiller à ce que l'**axe de rotation** soit un **axe principal d'inertie** du système.

Si l'axe de rotation est $\mathbf E_z$, l'équilibrage dynamique revient à montrer que les produits d'inertie $J_{xz}$ et $J_{yz}$ sont nuls (voir [[Tenseur d'inertie]]), avec $J_{ij} = -\int\sigma_i\sigma_j\,dm$ et $\boldsymbol\sigma$ la position de $dm$ par rapport au point de l'axe choisi.

## D'où viennent les efforts parasites

Solide tournant d'un angle $\alpha$ autour de l'axe fixe $\mathbf e_3$, $\boldsymbol\omega = \dot\alpha\,\mathbf e_3$, centre d'inertie à la distance $b$ de l'axe.

**Forces** ([[Théorème I - quantité de mouvement]]) : $m\ddot{\mathbf c}$ contient un terme centripète de norme $mb\dot\alpha^2$ et un terme tangentiel $mb\ddot\alpha$. Les paliers doivent les fournir. Ils disparaissent si $b = 0$ : c'est l'équilibrage statique.

**Moments** ([[Théorème II - moment cinétique]]) : dans des axes liés au solide, $\mathbf H = \dot\alpha\,(J_{13}\mathbf e_1 + J_{23}\mathbf e_2 + J_{33}\mathbf e_3)$, d'où

$$\dot{\mathbf H} = (J_{13}\ddot\alpha - J_{23}\dot\alpha^2)\,\mathbf e_1 + (J_{23}\ddot\alpha + J_{13}\dot\alpha^2)\,\mathbf e_2 + J_{33}\ddot\alpha\,\mathbf e_3$$

Les composantes selon $\mathbf e_1$ et $\mathbf e_2$ sont des moments que les paliers doivent exercer en plus de ceux de la pesanteur. Ils disparaissent si $J_{13} = J_{23} = 0$, c'est-à-dire si $\mathbf e_3$ est un axe principal : c'est l'équilibrage dynamique.

Un rotor peut être équilibré statiquement sans l'être dynamiquement (deux masses égales opposées mais décalées le long de l'axe).

Voir aussi [[Centre d'inertie]].
