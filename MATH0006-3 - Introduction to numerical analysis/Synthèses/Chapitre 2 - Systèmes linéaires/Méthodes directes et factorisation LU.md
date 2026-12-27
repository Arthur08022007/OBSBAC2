# Méthodes directes et factorisation LU

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Interpolation et régression]] · suivant : [[Conditionnement et erreurs]]

> [!warning] Tombé à l'examen
> **À toutes les sessions dont j'ai l'énoncé** (2015 à 2019, 2025, 2026). Presque toujours : « calcule LU », puis « sers-t'en pour… » un système, une itération de Newton ou une puissance inverse. **Janvier 2026** (10 pts) : LU avec pivotage partiel.

## Système triangulaire

On part de la dernière équation et on remonte (substitution arrière) :

$$x_i=\frac{b_i-\sum_{k=i+1}^nu_{ik}x_k}{u_{ii}},\qquad i=n,\dots,1\qquad\text{coût}\approx n^2$$

## Élimination de Gauss

On crée des zéros sous chaque pivot avec $R_i\leftarrow R_i-m_{ik}R_k$ ($R_i$ = ligne $i$), où $m_{ik}=a_{ik}/a_{kk}$.

$$\text{coût}=\tfrac23n^3+\tfrac12n^2-\tfrac76n\;\approx\;\boxed{\tfrac23n^3}$$

## Factorisation LU

Sans permutation, l'élimination fournit directement $A=LU$ : $U$ est la matrice finale, et $L$ contient les **multiplicateurs** $m_{ik}$ sous une diagonale de 1 : $L=(m_{ik})$ pour $i\ge k$ et $U=(a_{kj}^{(k)})$ pour $k\le j$.

$$Ax=b\iff\boxed{Ly=b\ \text{(descente)},\quad Ux=y\ \text{(remontée)}}$$

> [!tip] Le signe dans L
> Si tu fais $R_2\leftarrow R_2-\mathbf{2}R_1$, tu écris $\mathbf{+2}$ dans $L$. Si tu fais $R_2\leftarrow R_2+3R_1$, tu écris $-3$. Vérifie toujours en remultipliant une ligne de $LU$.

### Pourquoi LU et pas l'inverse ? (question de cours récurrente)

| | LU | $A^{-1}$ |
| --- | --- | --- |
| préparation | $\frac23n^3$ | $\frac53n^3$ ($LU$ puis $n$ systèmes) ou $n^3$ (Gauss-Jordan) |
| chaque nouveau $b$ | $2n^2-n$ | $2n^2-n$ |
| mémoire, matrice dense | $n^2$ | $n^2$ |
| mémoire, tridiagonale | $\approx3n$ | $n^2$ : l'inverse est en général **pleine** |
| résolution, tridiagonale | $\mathcal O(n)$ | $\mathcal O(n^2)$ |

Donc : **on ne calcule jamais l'inverse**. Et LU se paie une seule fois : pour plusieurs $b$ avec la même matrice, chaque système suivant ne coûte que $\mathcal O(n^2)$ (vrai ou faux de janv. 2025).

> [!note] Janv. 2026 : « stocker LU prend moins de place que $A^{-1}$ »
> Le corrigé accepte les deux réponses, **si elles sont justifiées** : faux si la matrice est dense ($n^2$ dans les deux cas), vrai si elle est creuse (LU reste souvent creuse, pas l'inverse).

## Pivotage

Un pivot nul bloque l'algorithme. Un pivot **presque** nul est pire : il donne de grands multiplicateurs, qui amplifient les erreurs d'arrondi sans prévenir.

**L'exemple du cours**, avec le pivot $0{,}0001$ et 4 chiffres : on trouve $(0,0,1)$ au lieu de $(1;-1{,}0001;1{,}0001)$.

- **Partiel** : à chaque étape, on amène en pivot le plus grand $\lvert a_{ik}\rvert$ de la **colonne** courante, par échange de lignes. Alors tous les $\lvert m_{ik}\rvert\le1$. Coût supplémentaire $\mathcal O(n^2)$ : négligeable.
- **Complet** : on cherche le plus grand élément de toute la **sous-matrice** restante, avec échange de lignes **et** de colonnes. Plus stable, mais les comparaisons coûtent $\mathcal O(n^3)$ et il faut réordonner les inconnues. En pratique, le partiel suffit.

Avec permutations : $\boxed{PA=LU}$, et on résout $Ly=Pb$ puis $Ux=y$.

> [!warning] Les deux oublis classiques
> 1. Quand tu échanges deux lignes de $U$, échange aussi les multiplicateurs **déjà écrits** dans $L$, mais pas la diagonale de 1.
> 2. Applique la même permutation à $b$.

## Exemple résolu - LU avec pivotage partiel (janv. 2026)

$$A=\begin{pmatrix}1&1&1\\2&2&1\\-1&3&-1\end{pmatrix},\qquad b=\begin{pmatrix}1{,}1\\1{,}4\\0\end{pmatrix}$$

**Colonne 1.** Le plus grand est 2 : on échange $R_1$ et $R_2$. Puis $R_2\leftarrow R_2-\frac12R_1$ et $R_3\leftarrow R_3+\frac12R_1$ :

$$\begin{pmatrix}2&2&1\\0&0&\frac12\\0&4&-\frac12\end{pmatrix}\qquad m_{21}=\tfrac12,\ m_{31}=-\tfrac12$$

**Colonne 2.** Le plus grand est 4 : on échange $R_2$ et $R_3$, **y compris** $m_{21}$ et $m_{31}$. Il n'y a plus rien à éliminer.

$$PA=\underbrace{\begin{pmatrix}1&0&0\\-\frac12&1&0\\\frac12&0&1\end{pmatrix}}_L\underbrace{\begin{pmatrix}2&2&1\\0&4&-\frac12\\0&0&\frac12\end{pmatrix}}_U,\qquad P=\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix},\qquad Pb=\begin{pmatrix}1{,}4\\0\\1{,}1\end{pmatrix}$$

**Descente** : $y=(1{,}4;\ 0{,}7;\ 0{,}4)$. **Remontée** : $x_3=0{,}8$, puis $x_2=0{,}275$, puis $x_1=0{,}025$.

Vérification dans la 3e équation de départ : $-0{,}025+0{,}825-0{,}8=0$ ✓

La suite de la question (précision du résultat) est dans [[Conditionnement et erreurs#Exemple résolu - borne sur la précision (janv. 2026)|la note suivante]].

## Où relire

- triangulaire : [[2017 - 2.Linear system.pdf#page=5|slide 2-5]] ; Gauss : [[2017 - 2.Linear system.pdf#page=6|slide 2-6]], [[2017 - 2.Linear system.pdf#page=7|slide 2-7]] ; pivots : [[2017 - 2.Linear system.pdf#page=8|slide 2-8]], [[2017 - 2.Linear system.pdf#page=9|slide 2-9]]
- LU : [[2017 - 2.Linear system.pdf#page=10|slide 2-10]], [[2017 - 2.Linear system.pdf#page=11|slide 2-11]] ; LU contre inverse : [[2017 - 2.Linear system.pdf#page=12|slide 2-12]] à [[2017 - 2.Linear system.pdf#page=16|2-16]]
- exercices : [[2016 - TP2 - Solution.pdf#page=4|TP2, question 3]]
