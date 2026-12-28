# Méthodes directes et factorisation LU

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · suivant : [[Conditionnement et erreurs]]

*Repère : 🔴 = absent du formulaire de janvier 2026, à connaître par cœur.*

> [!warning] Tombé à l'examen
> **À toutes les sessions dont on a l'énoncé** (2015 à 2019, 2025, 2026). Presque toujours : « calcule LU », puis « sers-t'en pour… » un système, une itération de Newton ou une puissance inverse. **Janvier 2026** (10 pts) : LU avec pivotage partiel.

Environ 75 % des problèmes scientifiques concrets passent par un système linéaire. La théorie est ancienne, mais pas toujours utilisable : la règle de Cramer coûte de l'ordre de $n!$ opérations.

## Système triangulaire

On part de la dernière équation et on remonte (*backward substitution*) :

> [!danger] 🔴 Pas dans le formulaire
> $$x_i=\frac{b_i-\sum_{k=i+1}^nu_{ik}x_k}{u_{ii}},\qquad i=n,n-1,\dots,1\qquad\text{coût}=n^2+n=\mathcal O(n^2)$$

Le compte : l'étape $i$ demande $n-i$ additions, $n-i$ multiplications, 1 soustraction et 1 division, soit $2n-2i+2$ opérations. On somme sur $i$.

## Élimination de Gauss

> [!danger] 🔴 Pas dans le formulaire
> On crée des zéros sous chaque pivot avec $R_i\leftarrow R_i-m_{ik}R_k$, où $m_{ik}=a_{ik}/a_{kk}$.
>
> $$\text{coût}=\tfrac23n^3+\tfrac12n^2-\tfrac76n\;\approx\;\boxed{\tfrac23n^3}$$

**Exemple du cours** (slides 6 à 9) :

$$\left(\begin{array}{cccc|c}1&2&3&4&1\\1&0&1&0&2\\0&1&2&2&3\\1&-1&2&0&4\end{array}\right)\longrightarrow\left(\begin{array}{cccc|c}1&2&3&4&1\\0&-2&-2&-4&1\\0&0&1&0&\frac72\\0&0&0&2&-\frac{11}2\end{array}\right)\Rightarrow x=\left(-\tfrac32;\tfrac32;\tfrac72;-\tfrac{11}4\right)$$

> [!note] La slide 9 donne un autre résultat
> Elle écrit $\frac52$ à la troisième ligne, d'où une solution différente. Or $R_3+\frac12R_2$ donne $3+\frac12=\frac72$. Contrôle avec les équations de départ : $x_1+x_3=-\frac32+\frac72=2$ ✓ et $x_2+2x_3+2x_4=\frac32+7-\frac{11}2=3$ ✓

## Factorisation LU

Si Gauss passe **sans permuter de lignes**, il fournit directement $A=LU$ : $U$ est la matrice finale, et $L$ contient les multiplicateurs $m_{ik}$ sous une diagonale de 1.

> [!danger] 🔴 Pas dans le formulaire
> $$Ax=b\iff\boxed{Ly=b\ \text{(descente)},\quad Ux=y\ \text{(remontée)}}$$

> [!tip] Le signe dans L
> $R_2\leftarrow R_2-\mathbf{2}R_1$ donne $\mathbf{+2}$ dans $L$ ; $R_2\leftarrow R_2+3R_1$ donne $-3$. Vérifie en remultipliant une ligne de $LU$.

### Pourquoi LU et pas l'inverse ? (question de cours récurrente)

| 🔴 Coûts | LU | $A^{-1}$ |
| --- | --- | --- |
| préparation | $\frac23n^3$ | $\frac53n^3$ (LU, puis $n$ systèmes) ou $n^3$ (Gauss-Jordan) |
| chaque nouveau $b$ | $2n^2-n$ | $2n^2-n$ |
| mémoire, matrice pleine | $n^2$ | $n^2$ |
| mémoire, tridiagonale | $\approx3n$ | $n^2$ : l'inverse est en général **pleine** |
| résolution, tridiagonale | $\mathcal O(n)$ | $\mathcal O(n^2)$ |

En plus, calculer l'inverse peut être numériquement instable, et LU se prête mieux aux permutations.

> [!danger] La règle du prof (slide 19)
> « *Never compute the inverse of a matrix! If you do compute an inverse in this lecture, you will be penalized!* » Tu peux **écrire** $A^{-1}b$, mais ça veut dire « résoudre $Ax=b$ ».

LU se paie une seule fois : pour plusieurs $b$ avec la même matrice, chaque système suivant ne coûte que $\mathcal O(n^2)$ (vrai ou faux de janv. 2025).

> [!note] Janv. 2026 : « stocker LU prend moins de place que $A^{-1}$ »
> Le corrigé accepte les deux réponses **si elles sont justifiées** : faux si la matrice est pleine ($n^2$ dans les deux cas), vrai si elle est creuse (LU le reste souvent, pas l'inverse).

## Pivotage

Un pivot **nul** bloque l'algorithme : il faut permuter des lignes (si tous les candidats sont nuls, la matrice est singulière). Un pivot **presque nul** est plus sournois : il donne d'énormes multiplicateurs qui amplifient les arrondis.

**Exemple du cours** (slide 12) : avec le pivot $0{,}0001$ et 4 chiffres significatifs, on trouve $(0;0;1)$ au lieu de $(1;-1{,}0001;1{,}0001)$.

- **Partiel** : on amène en pivot le plus grand $\lvert a_{ik}\rvert$ de la **colonne** courante, par échange de lignes. Alors tous les $\lvert m_{ik}\rvert\le1$. Surcoût $\mathcal O(n^2)$, négligeable.
- **Complet** : on cherche le plus grand élément de toute la **sous-matrice** restante, avec échange de lignes **et** de colonnes. Plus stable, mais $\mathcal O(n^3)$ comparaisons, et les inconnues changent d'ordre.

🔴 Avec permutations de lignes : $\boxed{PA=LU}$, et on résout $Ly=Pb$ puis $Ux=y$.

> [!warning] Les deux oublis classiques
> 1. Quand tu échanges deux lignes de $U$, échange aussi les multiplicateurs **déjà écrits** dans $L$ (pas la diagonale de 1).
> 2. Applique la même permutation à $b$.

## Exemple résolu - LU avec pivotage partiel (janv. 2026)

$$A=\begin{pmatrix}1&1&1\\2&2&1\\-1&3&-1\end{pmatrix},\qquad b=\begin{pmatrix}1{,}1\\1{,}4\\0\end{pmatrix}$$

**Colonne 1.** Le plus grand est 2 : on échange $R_1$ et $R_2$, puis $R_2\leftarrow R_2-\frac12R_1$ et $R_3\leftarrow R_3+\frac12R_1$ :

$$\begin{pmatrix}2&2&1\\0&0&\frac12\\0&4&-\frac12\end{pmatrix}\qquad m_{21}=\tfrac12,\ m_{31}=-\tfrac12$$

**Colonne 2.** Le plus grand est 4 : on échange $R_2$ et $R_3$, **y compris** $m_{21}$ et $m_{31}$. Il n'y a plus rien à éliminer, $m_{32}=0$.

$$PA=\underbrace{\begin{pmatrix}1&0&0\\-\frac12&1&0\\\frac12&0&1\end{pmatrix}}_L\underbrace{\begin{pmatrix}2&2&1\\0&4&-\frac12\\0&0&\frac12\end{pmatrix}}_U,\qquad Pb=\begin{pmatrix}1{,}4\\0\\1{,}1\end{pmatrix}$$

**Descente** $Ly=Pb$ : $y_1=1{,}4$ ; $y_2=0+\frac12\cdot1{,}4=0{,}7$ ; $y_3=1{,}1-\frac12\cdot1{,}4=0{,}4$.

**Remontée** $Ux=y$ : $x_3=\dfrac{0{,}4}{0{,}5}=0{,}8$ ; $x_2=\dfrac{0{,}7+0{,}4}4=0{,}275$ ; $x_1=\dfrac{1{,}4-0{,}55-0{,}8}2=0{,}025$.

$$\boxed{x=(0{,}025;\ 0{,}275;\ 0{,}8)}$$

Vérification dans la troisième équation : $-0{,}025+0{,}825-0{,}8=0$ ✓ La suite de la question est dans [[Conditionnement et erreurs#Exemple résolu - borne sur la précision (janv. 2026)|la note suivante]].

## Où relire

- triangulaire : [[1.linear_2025.pdf#page=4|slides 4]] et [[1.linear_2025.pdf#page=5|5]] ; Gauss : [[1.linear_2025.pdf#page=6|6 à 10]] ; pivots : [[1.linear_2025.pdf#page=11|11]], [[1.linear_2025.pdf#page=12|12]]
- LU : [[1.linear_2025.pdf#page=13|13]], [[1.linear_2025.pdf#page=14|14]] ; LU contre inverse : [[1.linear_2025.pdf#page=15|15 à 19]]
- exercices : [[2017 - TP2 - Enoncé.pdf#page=1|TP2, question 3]] et son [[2016 - TP2 - Solution.pdf#page=4|corrigé]]
