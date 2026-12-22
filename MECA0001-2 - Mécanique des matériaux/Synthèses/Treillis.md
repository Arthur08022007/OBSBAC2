# Treillis

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Diagrammes MNT]] · suivant : [[Cercle de Mohr]]

## Définition

Structure faite de **barres** assemblées par des **rotules parfaites**, dont les axes sont **concourants** aux nœuds (excentricité $e = 0$ dans ce cours), et chargée **uniquement aux nœuds**.

On en déduit que chaque barre ne reprend que de l'**effort normal** $N$ (pas de $T$ ni de $M$). Une force appliquée entre deux nœuds créerait un moment dans la barre.

## Isostaticité

Avec $n$ nœuds, $b$ barres et $r$ réactions d'appui :

$$\boxed{2n = b + r}$$

(2 équations d'équilibre par nœud ; inconnues : $b$ efforts + $r$ réactions)

> [!warning] Isostatique ne veut pas dire stable. Un treillis rectangulaire non triangulé vérifie $2n = b + r$ mais forme un **mécanisme**. Un treillis peut aussi être intérieurement résoluble tout en étant **extérieurement hyperstatique** : il faut alors résoudre les réactions en même temps que les barres.

## Barres à effort nul (à repérer d'abord)

Pour un **nœud non chargé** :
- 2 barres non alignées : $N_1 = N_2 = 0$ ;
- 3 barres dont 2 alignées : $N_1 = N_2$ (les alignées) et $N_3 = 0$.

Ces barres peuvent ensuite être retirées du calcul.

## Méthodes de résolution

**Nœud à nœud** : on avance de nœud en nœud, en partant d'un nœud qui n'a que **2 inconnues** (équilibres $H$ et $V$). Elle n'est pas toujours applicable : si aucun nœud n'a 2 inconnues, on passe à Ritter.

**Méthode de Ritter (coupe)** : couper **au plus 3 barres** non concourantes et écrire les 3 équilibres d'un des deux morceaux. Prendre les moments autour du point de concours de deux des barres coupées donne directement l'effort dans la troisième. C'est la méthode à utiliser quand on cherche **quelques barres seulement**.

Convention : on dessine les $N$ en **traction** (sortant du nœud). Un résultat négatif indique une compression.

## Méthode (TP « Treillis »)

1. Vérifier $2n = b + r$ et la stabilité (triangulation).
2. Calculer les réactions d'appui si possible (structure entière).
3. Repérer les barres à effort nul.
4. Nœud à nœud ou Ritter, selon ce qui est demandé.
5. Indiquer traction / compression pour chaque barre.

## Exemples résolus

- [[TP04_Treillis.pdf]] (intitulé « TP07 » dans le document) : ex. 139, 140, 274 du livre de MdM.

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=32|Cahier de TP p. 32-34]]
- [[2019 - Synthèse.pdf#page=2|Synthèse 2019 p. 2-3]]
- [[MECA0001-2 - Mécanique des matériaux/support de cours/synthèses/2021 - Synthèse.pdf|Synthèse 2021]], § 4
