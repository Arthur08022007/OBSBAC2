# Formulaire - Analyse numérique

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · voir aussi : [[Questions d'examen - Analyse numérique]]

Transcription du formulaire de l'examen de **janvier 2019** ([[2019 - Janv - Enoncé.pdf#page=5|page 5 de l'énoncé]]). La page originale est en bas de cette note.

> [!warning] Ce n'est pas le formulaire le plus récent
> Celui de [[2026 - Janv - Solution_Jean Putters.pdf#page=8|janvier 2026]] ne donne plus les équations normales, les erreurs d'interpolation et d'intégration, ni le simplexe. Il ajoute la sécante, $A-\lambda_1v_1v_1^T$, Euler, Runge-Kutta 2, Adams et une base de polynômes orthogonaux.

## Interpolation et régression

**Taylor**

$$f(x+h)=\sum_{k=0}^n\frac{f^{(k)}(x)}{k!}h^k+\frac{f^{(n+1)}(\xi)}{(n+1)!}h^{n+1}$$

**Lagrange**

$$P(t)=\sum_{i=1}^nu(x_i)\,l_i(t)\quad\text{et}\quad l_i(t)=\frac{\prod_{j\ne i}(t-x_j)}{\prod_{j\ne i}(x_i-x_j)}$$

**Erreur d'interpolation**

$$e(x)=\frac{u^{(n)}(\xi)}{n!}(x-x_1)\cdots(x-x_n)$$

**Régression** : $\phi(x)=\sum_{j=1}^ka_j\phi_j(x)$

$$\begin{pmatrix}\langle\phi_0,\phi_0\rangle&\langle\phi_0,\phi_1\rangle&\cdots&\langle\phi_0,\phi_k\rangle\\\langle\phi_1,\phi_0\rangle&\langle\phi_1,\phi_1\rangle&\cdots&\langle\phi_1,\phi_k\rangle\\\vdots&&\ddots&\vdots\\\langle\phi_k,\phi_0\rangle&\langle\phi_k,\phi_1\rangle&\cdots&\langle\phi_k,\phi_k\rangle\end{pmatrix}\begin{pmatrix}a_0\\a_1\\\vdots\\a_k\end{pmatrix}=\begin{pmatrix}\langle u,\phi_0\rangle\\\langle u,\phi_1\rangle\\\vdots\\\langle u,\phi_k\rangle\end{pmatrix}$$

avec $\langle f,g\rangle=\sum_{i=1}^nf(x_i)g(x_i)$

**Variances**

$$\sigma_k^2=\frac1n\left(\langle u,u\rangle-\sum_{i=0}^k\frac{\langle u,p_i\rangle^2}{\langle p_i,p_i\rangle}\right)$$

## Systèmes linéaires

**Normes matricielles**

$$\|A\|_1=\max_{1\le j\le n}\sum_{i=1}^n|a_{ij}|\qquad\|A\|_2=(\text{plus grande valeur propre de }A^TA)^{1/2}$$

$$\|A\|_\infty=\max_{1\le i\le n}\sum_{j=1}^n|a_{ij}|\qquad\|A\|_F=\left(\sum_{i,j=1}^n|a_{ij}|^2\right)^{1/2}$$

**Nombre de conditionnement** : $\kappa(A)=\|A\|\|A^{-1}\|$

**Méthodes itératives** : $x^{(k)}=Q^{-1}[(Q-A)x^{(k-1)}+b]$

## Simplexe

**Variable qui sort de la base**

$$\arg\min_{i\in B\,|\,\bar a_{ij}>0}\frac{\bar b_i}{\bar a_{ij}}$$

**Coûts réduits** : $\bar c_j:=c_j-c_B^TA_B^{-1}A_j$

## Systèmes non linéaires

**Newton pour un système**

$$\underline x_{k+1}=\underline x_k-\left(\frac{\partial F(\underline x_k)}{\partial\underline x}\right)^{-1}F(\underline x_k)$$

**Mise à jour de quasi-Newton**

$$A_k=A_{k-1}+\frac{(\underline y_{k-1}-A_{k-1}\underline d_{k-1})\,\underline d_{k-1}^T}{\underline d_{k-1}^T\underline d_{k-1}}$$

## Dérivation

**Différences centrées**

$$\frac{f(x+h)-f(x-h)}{2h},\qquad\frac{f(x-2h)-8f(x-h)+8f(x+h)-f(x+2h)}{12h}$$

**Différence centrée pour la dérivée seconde**

$$\frac{f(x+h)-2f(x)+f(x-h)}{h^2}$$

**Richardson**, avec les pas $h,hq,hq^2,hq^3,\dots$

$$G_{i,j}=\frac{G_{i,j-1}-q^j\,G_{i-1,j-1}}{1-q^j}$$

> [!warning] Ma remarque, absente du formulaire
> Cette version en $q^j$ suppose que **toutes** les puissances de $h$ sont dans l'erreur. Pour une formule centrée ou les trapèzes (puissances paires), il faut remplacer $q^j$ par $q^{2j}$. Les formulaires de 2025 et 2026 écrivent directement $q^{kj}$. → [[Dérivation numérique et Richardson#Extrapolation de Richardson|explication]]

## Intégration

**Newton-Cotes**, $\displaystyle\int_a^bf(x)\,dx\approx$

| Méthode | Formule |
| --- | --- |
| Trapèze | $\frac{b-a}2\left(f(a)+f(b)\right)$ |
| Simpson | $\frac{b-a}2\left(\frac13f(a)+\frac43f(\frac{a+b}2)+\frac13f(b)\right)$ |
| Simpson 3/8 | $\frac{b-a}2\left(\frac14f(a)+\frac34f(\frac{2a+b}3)+\frac34f(\frac{a+2b}3)+\frac14f(b)\right)$ |

**Erreur d'intégration** (trapèzes) : $I-T_h=-\frac1{12}(b-a)h^2f''(\xi)$

**Gauss-Legendre**

| $n$ | Racines | Poids |
| :-: | --- | --- |
| 1 | $-\sqrt{\frac13},\ \sqrt{\frac13}$ | $1,\ 1$ |
| 2 | $-\sqrt{\frac35},\ 0,\ \sqrt{\frac35}$ | $\frac59,\ \frac89,\ \frac59$ |

## Page originale

![[2019 - Janv - Formulaire.pdf#page=1]]
