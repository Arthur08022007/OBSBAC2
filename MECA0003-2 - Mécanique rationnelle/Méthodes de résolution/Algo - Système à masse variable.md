# Algo - Système à masse variable

Fusée, glaçon qui fond, boule de neige qui grossit. Sorti en août 2023 (fusée) et janvier 2025 (glaçon). Source : TP 3. Cours : [[Système à masse variable]].

## Algorithme

1. **Délimiter le système** et écrire $m(t)$ (donnée, ou à déduire d'un débit).
2. **Dériver** $\dot m$, avec son signe. Ne jamais ajouter de moins à la main.
3. **Exprimer $\mathbf w$**, vitesse des matières **par rapport au système** (avant absorption, après éjection) : $\mathbf w = \mathbf v_a - \dot{\mathbf s}$.
   - Matières au repos absolu ($\mathbf v_a = 0$ : glaçon dont l'eau tombe, neige au sol) : $\mathbf w = -\dot{\mathbf s}$.
   - Gaz éjectés à vitesse relative constante vers l'arrière : $\mathbf w = -w\,\mathbf e$.
4. **Poussée** $\mathbf P = \dot m\,\mathbf w$, puis **équation** $m\ddot{\mathbf s} = \mathbf G + \mathbf P$.
5. **Contrôle du sens** : éjection vers l'arrière ($\dot m < 0$) donne une poussée vers l'avant ; capture de matière immobile ($\dot m > 0$, $\mathbf w = -\dot{\mathbf s}$) freine.
6. **Résoudre** (souvent linéaire à coefficients constants grâce à $m = m_0e^{-\beta t}$, car $\dot m/m = -\beta$).
7. **Découper en phases** : la combustion s'arrête quand le combustible est épuisé. Reporter position et vitesse finales comme conditions initiales de la phase suivante.

## Exemple : fusée (août 2023)

$m = m_0e^{-\beta t}$, gaz éjectés à la vitesse relative $w$ vers le bas, combustible $\gamma m_0$.

- $\mathbf P = \dot m\,\mathbf w = -\beta m(-w\,\mathbf E_z) = \beta mw\,\mathbf E_z$, d'où $\ddot z = -g + \beta w$.
- Décollage immédiat si $\beta w > g$.
- Mouvement rectiligne vertical (accélération et vitesse initiales verticales, raisonnement « de proche en proche »).
- $z(t) = (\beta w - g)\,t^2/2$.
- Fin de combustion : $m_0e^{-\beta t_c} = (1 - \gamma)m_0$, donc $t_c = -\ln(1-\gamma)/\beta$.
- Phase balistique ensuite. Hauteur maximale $H = \dfrac{\beta w t_c^2}{2}\left(\dfrac{\beta w}{g} - 1\right)$. Contrôle dimensionnel : $[\beta w/g] = 1$, $[\beta wt_c^2] = L$.

## Exemple : glaçon qui fond (janvier 2025)

$m = m_0e^{-\alpha t}$, eau à vitesse absolue nulle : $\mathbf w = -\dot{\mathbf s}$, $\mathbf P = \alpha m\dot{\mathbf s}$.

$$\ddot{\mathbf s} - \alpha\dot{\mathbf s} = \mathbf g \quad\Rightarrow\quad \mathbf s = \left(\frac{\mathbf v_0}{\alpha} + \frac{\mathbf g}{\alpha^2}\right)\left(e^{\alpha t} - 1\right) - \frac{\mathbf g\,t}{\alpha}$$

La masse perdue emporte une quantité de mouvement nulle : le glaçon est **accéléré** (la poussée est dans le sens de la vitesse).

## Pièges

- $\mathbf w$ est une vitesse **relative** au système. Si l'énoncé donne une vitesse absolue, convertir.
- $\frac{d}{dt}(m\dot{\mathbf s}) = \mathbf F$ n'est juste que si les matières échangées sont au repos absolu.
- Penser à la phase sans poussée après l'épuisement.
