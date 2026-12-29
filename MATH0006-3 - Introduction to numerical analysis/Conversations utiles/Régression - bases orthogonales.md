---
tags: [ananum, régression, conversation]
---
> [!warning] On fait cela pour ne pas avoir à résoudre un gros système Ax=b mais cela permet de rendre A diagonale rendant le calcul simple et direct. La calcul passe d'un polynome de la forme 
> a²+bx+c => a+b(x-2)+c(x²-4x+2)



$$\begin{pmatrix}\langle q_0,q_0\rangle&0&0\\0&\langle q_1,q_1\rangle&0\\0&0&\langle q_2,q_2\rangle\end{pmatrix}\begin{pmatrix}a_0\\a_1\\a_2\end{pmatrix}=\begin{pmatrix}\langle u,q_0\rangle\\\langle u,q_1\rangle\\\langle u,q_2\rangle\end{pmatrix}$$

on a alors 

$$\boxed{a_k=\frac{\langle u,q_k\rangle}{\langle q_k,q_k\rangle}}$$





# Régression : la manipulation avec les bases orthogonales

> Contexte : [[2026 - Août - Enoncé.pdf#page=4|août 2026]], question 4. Voir aussi [[3.1 - Interpolation et régression#Choisir le degré]].

## 1. Ce qu'on cherche

On a 5 mesures $u=(2,6,7,5,2)$ aux points $s=0,1,2,3,4$. On veut le polynôme $P$ de degré 2 qui s'en approche le plus, c'est-à-dire qui minimise

$$\sum_{i=0}^{4}\big(u_i-P(s_i)\big)^2$$

**Point clé :** on ne regarde une fonction **qu'en ces 5 points**. Une fonction devient donc simplement une liste de 5 nombres, un vecteur. Par exemple :
- la fonction $1$ devient $(1,1,1,1,1)$ ;
- la fonction $s$ devient $(0,1,2,3,4)$ ;
- la fonction $s^2$ devient $(0,1,4,9,16)$.

Le **produit scalaire** du formulaire est le produit scalaire habituel de ces vecteurs :

$$\langle f,g\rangle=\sum_{i=0}^{4}f(i)\,g(i)$$

## 2. Avec la base naïve $1,s,s^2$ : un système à résoudre

On écrit $P(s)=c_0+c_1s+c_2s^2$. Minimiser l'erreur conduit aux **équations normales**, un système $3\times3$ :

$$\begin{pmatrix}\langle 1,1\rangle&\langle 1,s\rangle&\langle 1,s^2\rangle\\\langle s,1\rangle&\langle s,s\rangle&\langle s,s^2\rangle\\\langle s^2,1\rangle&\langle s^2,s\rangle&\langle s^2,s^2\rangle\end{pmatrix}\begin{pmatrix}c_0\\c_1\\c_2\end{pmatrix}=\begin{pmatrix}\langle u,1\rangle\\\langle u,s\rangle\\\langle u,s^2\rangle\end{pmatrix}$$

Avec les chiffres de l'exercice :

$$\begin{pmatrix}5&10&30\\10&30&100\\30&100&354\end{pmatrix}\begin{pmatrix}c_0\\c_1\\c_2\end{pmatrix}=\begin{pmatrix}22\\43\\111\end{pmatrix}$$

C'est faisable, mais les coefficients sont **tous couplés** : il faut un pivot de Gauss complet. De plus, si on passe au degré 3, il faut tout recommencer.

## 3. Avec une base orthogonale, le système devient diagonal

On remplace $1,s,s^2$ par d'autres polynômes $q_0,q_1,q_2$ (ceux du formulaire), choisis pour être **orthogonaux** entre eux :

$$\langle q_i,q_j\rangle=0\quad\text{si }i\neq j$$

**Exemple de vérification :** $q_1=(-2,-1,0,1,2)$ et $q_2=(2,-1,-2,-1,2)$. On calcule

$$\langle q_1,q_2\rangle=-4+1+0-1+4=0\;✓$$

On écrit maintenant $P=a_0q_0+a_1q_1+a_2q_2$. Dans la matrice du système, tous les termes hors diagonale sont des $\langle q_i,q_j\rangle$ avec $i\neq j$, donc ils valent 0 :

$$\begin{pmatrix}\langle q_0,q_0\rangle&0&0\\0&\langle q_1,q_1\rangle&0\\0&0&\langle q_2,q_2\rangle\end{pmatrix}\begin{pmatrix}a_0\\a_1\\a_2\end{pmatrix}=\begin{pmatrix}\langle u,q_0\rangle\\\langle u,q_1\rangle\\\langle u,q_2\rangle\end{pmatrix}$$

Chaque ligne se résout seule :

$$\boxed{a_k=\frac{\langle u,q_k\rangle}{\langle q_k,q_k\rangle}}$$

C'est toute la « manipulation » : un produit scalaire, puis une division, pour chaque coefficient.

## 4. L'image géométrique

C'est comme lire les coordonnées d'un vecteur dans le plan.

- **Avec des axes perpendiculaires** ($\vec i$, $\vec j$), on projette sur chaque axe séparément. La coordonnée vaut $\frac{\vec v\cdot\vec i}{\vec i\cdot\vec i}$, sans s'occuper de l'autre axe.
- **Avec des axes obliques**, projeter sur un axe « déborde » sur l'autre. Il faut résoudre un système.

La base $1,s,s^2$ correspond à des axes obliques : $\langle 1,s\rangle=10\neq0$. La base $q_0,q_1,q_2$ correspond à des axes perpendiculaires. Chaque $a_k$ est la **projection** de $u$ sur l'axe $q_k$.

## 5. D'où viennent les $q_k$ ? (Gram-Schmidt)

On part de $1,s,s^2$ et on retire à chaque polynôme sa composante le long des précédents.

- $q_0=1$.
- $q_1=s-\frac{\langle s,q_0\rangle}{\langle q_0,q_0\rangle}\,q_0=s-\frac{10}{5}=s-2$. C'est bien la formule du formulaire.
- $q_2$ s'obtient de la même façon à partir de $s^2$ et donne $s^2-4s+2$.

À l'examen, tu n'as pas à les recalculer : ils sont dans le formulaire. Mais **ils ne valent que pour les points $0,1,2,3,4$**. C'est pour cela qu'on a posé $s=2t$ : les temps $0;\ 0{,}5;\ \dots;\ 2$ deviennent $0,1,\dots,4$.

## 6. Pourquoi la variance devient simple aussi

Les $a_kq_k$ sont perpendiculaires entre eux et perpendiculaires à l'erreur $u-P$. On peut donc appliquer **Pythagore** :

$$\|u\|^2=\|P\|^2+\|u-P\|^2,\qquad\|P\|^2=\sum_k a_k^2\,\langle q_k,q_k\rangle=\sum_k\frac{\langle u,q_k\rangle^2}{\langle q_k,q_k\rangle}$$

L'erreur vaut donc $\langle u,u\rangle-\sum_k\frac{\langle u,q_k\rangle^2}{\langle q_k,q_k\rangle}$. C'est exactement la formule de $\sigma_k^2$ (au facteur $\frac1n$ près). Chaque degré ajouté **retire un terme positif**, ce qui explique pourquoi la variance ne peut que diminuer.

## 7. La recette, et la vérification

| Étape | Ce qu'on fait | Dans l'exercice |
| --- | --- | --- |
| 1 | Ramener les abscisses à $0,\dots,4$ | $s=2t$ |
| 2 | Calculer $\langle u,q_k\rangle$ en multipliant $u$ par chaque ligne du tableau | $22;\ -1;\ -17$ |
| 3 | Diviser par $\langle q_k,q_k\rangle$ (dernière colonne du tableau) | $a=4{,}4;\ -0{,}1;\ -1{,}214$ |
| 4 | Écrire $P=\sum a_kq_k$ avec les formules explicites, développer, puis revenir à $t$ | $-4{,}86t^2+9{,}51t+2{,}17$ |

**Vérification :** la solution du gros système de la section 2 donne $c=(2{,}171;\ 4{,}757;\ -1{,}214)$. Ce sont exactement les coefficients obtenus en développant $P(s)$ au point (ii). On contrôle la 1ʳᵉ ligne : $5(2{,}171)+10(4{,}757)+30(-1{,}214)\approx22$ ✓. On trouve **le même polynôme**, seulement beaucoup plus facilement.
