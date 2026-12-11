# Cellules électrochimiques et équation de Nernst

## Pile et électrolyse

- **Pile** : réaction rédox **spontanée** qui convertit de l'énergie chimique en travail électrique. Pile Daniell : $\text{Cu}^{2+}(aq) + \text{Zn}(s) \to \text{Cu}(s) + \text{Zn}^{2+}(aq)$ ; le zinc est l'anode (oxydation), le cuivre la cathode (réduction), un pont salin KCl ferme le circuit.
- **Électrolyse** : réaction rédox **forcée** (non spontanée), qui convertit un travail électrique en énergie chimique. Même cellule, réaction inverse : $\text{Cu}(s) + \text{Zn}^{2+}(aq) \to \text{Cu}^{2+}(aq) + \text{Zn}(s)$.

Voir aussi [[Enthalpie libre et travail utile]] pour le bilan réversible / irréversible.

## Bilan de Gibbs

$$dG = -SdT + VdP - T\delta_iS + \delta W_{élec}$$

Pour une cellule à $T$, $P$ constantes, **guidée réversiblement** ($\delta_iS = 0$) :

$$dG_{T,P} = \sum_i\mu_i\,dn_i = \Delta_rG\,d\xi = \delta W_{élec,rév} \qquad \begin{cases} < 0 & \text{pile} \\ > 0 & \text{électrolyse} \\ = 0 & \text{équilibre (pile vidée)} \end{cases}$$

## $\Delta_rG$ et force électromotrice

En fonctionnement réversible ($i \to 0$), la tension aux bornes vaut la force électromotrice $\varepsilon$, et $\delta W_{élec} = V\,dq = \varepsilon\,dq$. Pour un avancement $d\xi$, $n\,d\xi$ moles d'électrons circulent : $dq = -nF\,d\xi$ (pile Daniell : $n = 2$).

Constante de Faraday : $F = N_A\,e = 6{,}02\times10^{23} \times 1{,}6\times10^{-19} = 96\,485$ C mol⁻¹.

$$\boxed{\Delta_rG_{T,P} = -nF\varepsilon} \qquad \Delta_rG^\circ_T = -nF\varepsilon^\circ_T$$

## Constante d'équilibre d'une réaction rédox

Avec $\Delta_rG^\circ = -RT\ln K$ :

$$\ln K = \frac{nF}{RT}\,\varepsilon^\circ \qquad\xrightarrow{T = 298\,\text{K}}\qquad \log K = \frac{n\,\varepsilon^\circ}{0{,}06}$$

Mesurer $\varepsilon^\circ$ d'une pile réversible à $T$ donne donc $K(T)$.

## Équation de Nernst

Pour $a\,\text{Ox}_1 + b\,\text{Red}_2 \rightleftharpoons c\,\text{Red}_1 + d\,\text{Ox}_2$, on divise $\Delta_rG = \Delta_rG^\circ + RT\ln Q$ par $-nF$ :

$$\boxed{\varepsilon = \varepsilon^\circ - \frac{RT}{nF}\ln\frac{[\text{Red}_1]^c\,[\text{Ox}_2]^d}{[\text{Ox}_1]^a\,[\text{Red}_2]^b}}$$

À 298 K, $\dfrac{RT}{nF}\ln(\cdot) = \dfrac{0{,}06}{n}\log(\cdot)$. Quand la pile se vide, $Q \to K$ et $\varepsilon \to 0$.

## Coefficient de température d'une pile

Puisque $(\partial\Delta_rG/\partial T)_P = -\Delta_rS$ :

$$\left(\frac{\partial\varepsilon}{\partial T}\right)_P = \frac{\Delta_rS}{nF}$$

Mesurer $\varepsilon$ et sa variation avec $T$ donne $\Delta_rG$, $\Delta_rS$, puis $\Delta_rH = \Delta_rG + T\Delta_rS$ : c'est une autre méthode non calorimétrique.

## Potentiel standard d'électrode

Pour une demi-réaction à une électrode, $\text{Ox} + n\,e^- \rightleftharpoons \text{Red}$ :

$$\Delta_rG^\circ = -nF\varepsilon^\circ = -RT\ln K, \qquad \varepsilon^\circ = -\frac{\Delta_rG^\circ}{nF}$$

$\varepsilon^\circ$ est le potentiel standard de l'électrode (référencé à l'électrode standard à hydrogène). La f.é.m. d'une pile vaut $\varepsilon^\circ = \varepsilon^\circ_{cathode} - \varepsilon^\circ_{anode}$.

## Pièges

- $n$ est le nombre d'électrons échangés **par l'équation écrite** ; $\varepsilon$ ne dépend pas de l'écriture, $\Delta_rG$ oui.
- Pile spontanée : $\varepsilon > 0 \Leftrightarrow \Delta_rG < 0$.
- Le facteur 0,06 (ou 0,059) ne vaut qu'à 298 K et avec $\log$ décimal.
