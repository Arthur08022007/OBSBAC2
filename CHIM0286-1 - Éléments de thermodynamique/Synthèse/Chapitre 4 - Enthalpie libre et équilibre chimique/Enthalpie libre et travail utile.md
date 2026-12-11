# Enthalpie libre et travail utile

## Signification physique de $\Delta G$

À $T$ et $P$ constantes, $dG = dH - TdS$ et $dH = dU + PdV$. En injectant l'[[Équations de Gibbs|équation fondamentale]] avec $P_{syst} = P_{ext}$ :

$$\boxed{dG_{T,P} = \delta W_{utile} - T\delta_iS} \qquad \Delta G_{T,P} = W_{utile} - T\delta_iS$$

$W_{utile}$ est le travail autre que $PdV$ (électrique le plus souvent), compté positivement quand il est **reçu** par le système.

- **Transformation totalement réversible** (mécaniquement, thermiquement, chimiquement), $\delta_iS = 0$ :

$$\Delta G_{T,P} = W_{utile,rév}$$

- **Irréversibilité chimique**, $\delta_iS > 0$ :

$$\Delta G_{T,P} < W_{utile,irrév}$$

Comme $G$ est une fonction d'état, $\Delta G$ est le même dans les deux cas ; c'est le travail qui change.

## Pile et électrolyse

| | Réversible ($i \to 0$) | Réelle ($i \neq 0$) |
| :-- | :-- | :-- |
| **Pile** ($\Delta G < 0$, fournit du travail) | $W_{élec,rév} = \Delta G$ : travail fourni **maximal**, tension $V = \varepsilon - d\varepsilon$ | $W_{élec,irrév} > \Delta G$ : on récupère moins, $\lvert W_{irrév}\rvert < \lvert W_{rév}\rvert$ |
| **Électrolyse** ($\Delta G > 0$, reçoit du travail) | $W_{élec,rév} = \Delta G$ : travail à fournir **minimal**, tension $V = \varepsilon + d\varepsilon$ | $W_{élec,irrév} > \Delta G$ : il faut fournir plus |

La différence est dissipée par **effet Joule** :

- pile : $W_{élec,rév} = W_{élec,irrév} - T\delta_iS$, l'énergie chimique perdue l'est sous forme de chaleur ;
- électrolyse : $W_{élec,irrév} = W_{élec,rév} + T\delta_iS$, le travail supplémentaire est perdu en chaleur.

## Atteinte de l'équilibre

- **Pile** (par exemple $\text{Zn}(s) + \text{Cu}^{2+}(aq) \to \text{Zn}^{2+}(aq) + \text{Cu}(s)$) : en fonctionnement, $dG_{T,P} = \delta W_{utile} < 0$ ; une pile **vidée** a $dG_{T,P} = 0$, le système est à l'équilibre.
- **Réaction non rédox** ($W_{utile} = 0$) : $dG_{T,P} = -T\delta_iS < 0$ tant qu'elle avance spontanément, et $dG_{T,P} = 0$ à l'équilibre.

## Remarque

$-\Delta G$ est donc l'énergie « libre » au sens où c'est la part de l'énergie d'une réaction qu'on peut récupérer sous forme de travail utile, le reste ($T\Delta S$) étant forcément échangé comme chaleur. Suite : [[Cellules électrochimiques et équation de Nernst]].
