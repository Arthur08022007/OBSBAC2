# Boule de bowling

Sphère homogène de rayon $a$, masse $m$, $\mathbf J_C = \frac25 ma^2\,\mathbf I$, sur une piste horizontale avec frottement $\mu$. Elle part avec une vitesse $\dot{\mathbf c}_0$ et une rotation $\boldsymbol\omega_0$ quelconques. Exemple type d'application du [[Roulement sans glissement]] et de la [[Loi de frottement]].

## Démarche

| | Roulement sans glissement | Roulement avec glissement |
| --- | --- | --- |
| Équations | théorèmes généraux + $\mathbf v_K = \mathbf 0$ | théorèmes généraux + $\mathbf T = -\mu\vert N\vert\,\mathbf v_K/\Vert\mathbf v_K\Vert$ |
| Vérification | $\Vert\mathbf T\Vert\le\mu N$ ? | $\Vert\mathbf v_K\Vert\neq 0$ ? |
| Si oui | OK | OK |
| Si non | phase avec glissement | phase sans glissement |

Vitesse du point de contact : $\mathbf v_K = \dot{\mathbf c} + \boldsymbol\omega\wedge(-a\,\mathbf e_z)$.

## Résultats

**En RSG**, aucune force horizontale n'est nécessaire : $\mathbf T = \mathbf 0$. La boule garde un mouvement rectiligne uniforme et reste en RSG.

**En glissement**, $N = mg$ et le frottement vaut $-\mu mg\,\mathbf e$, où $\mathbf e = \mathbf v_K/\Vert\mathbf v_K\Vert$. On montre que $\mathbf e$ garde une **direction constante** :

$$\ddot{\mathbf c} = -\mu g\,\mathbf e, \qquad \dot{\boldsymbol\omega} = \frac{5\mu g}{2a}\,\mathbf e_z\wedge\mathbf e, \qquad \dot{\mathbf v}_K = -\frac72\mu g\,\mathbf e$$

- Si $\dot{\mathbf c}_0\parallel\mathbf e$ : mouvement rectiligne uniformément ralenti.
- Sinon : trajectoire **parabolique** (accélération constante non parallèle à la vitesse).

La norme de $\mathbf v_K$ décroît linéairement, et la boule passe en RSG à l'instant

$$t^* = \frac{2\,\Vert\mathbf v_{K,0}\Vert}{7\mu g}$$

Puissance dissipée pendant le glissement : $\mathcal P = -\mu mg\,\Vert\mathbf v_K\Vert$. Le glissement dissipe de l'énergie, le RSG non.

Voir aussi [[Mouvement plan du solide]] et [[Pendule plan et centre de percussion]] (boule de billard).
