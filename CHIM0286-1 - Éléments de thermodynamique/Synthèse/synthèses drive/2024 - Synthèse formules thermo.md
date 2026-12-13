---
source: "[[2024 - Synthèse formules thermo.pdf]]"
pages: 10-34
tags:
  - thermo
  - synthèse
---

# 2024 - Synthèse formules thermo (à partir de la p. 10)

> [!info] Source
> Retranscription des notes manuscrites de [[2024 - Synthèse formules thermo.pdf]], à partir de la page 10. Les schémas sont décrits en texte.
>
> Petites erreurs corrigées par rapport à l'original :
> - $dH = T\,dS \mathbf{+} V\,dP$ (écrit $-V\,dP$, p. 18)
> - $\Delta_r S^\circ_T = \Delta_r S^\circ_{298} + \int \frac{\Delta_r C_P}{\mathbf{T}}\,dT$ (le $/T$ manquait, p. 17)
> - $\Delta S_{ext} = -Q_{éch}/\mathbf{T}$ (écrit $/\Delta T$, p. 13)
> - Nernst : facteur $\frac{\mathbf{RT}}{\mathbf{nF}}$ (écrit $\frac{nF}{RT}$, p. 23)

---

# 3) Entropie $S$

$$\eta = \frac{\text{Effet désiré}}{\text{Apport d'énergie}}$$

## Cycle de Carnot

Cycle moteur/récepteur de $W$, **réversible**, le plus efficace possible.

**a) Détente isotherme** ($T_H$)
$$\Delta U = 0 \Rightarrow W = -\int P\,dV = -\int \frac{nRT}{V}\,dV = -nRT_H \ln\frac{V_2}{V_1} = -Q_H \qquad (a)$$

**b) Détente adiabatique réversible**
$$\Delta U = W = \int n\bar C_V\,dT = n\bar C_V\,(T_C - T_H)$$

**c) Compression isotherme** ($T_C$)
$$\Delta U = 0 \qquad W = -\int P\,dV = -\int\frac{nRT}{V}\,dV = -nRT_C\ln\frac{V_4}{V_3} = -Q_C \qquad (b)$$

**d) Compression adiabatique réversible**
$$W = n\bar C_V\,(T_H - T_C)$$

> [!note] Diagramme $P$-$V$
> Cycle a → b → c → d entre les isothermes $T_H$ (haut) et $T_C$ (bas).
> - Parcouru dans le sens horaire : $W_{out}$ → **moteur**
> - Parcouru dans le sens anti-horaire : $W_{in}$ → **récepteur**

**Cycle** : $\Delta U = 0 \Rightarrow \Delta U = W + Q_{in} - Q_{out} \iff$

> [!important]
> $$W_{net} = Q_C - Q_H$$

> [!important] Rendement (maximum théorique d'une machine réversible)
> $$\eta = \frac{-W}{Q_H} = 1 - \frac{T_C}{T_H} = \frac{\text{Effet désiré}}{\text{Apport d'énergie}}$$

Avec
- (a) $Q_H = nRT_H\ln\dfrac{V_2}{V_1}$
- (b) $Q_C = nRT_C\ln\dfrac{V_4}{V_3}$
- $\dfrac{V_4}{V_3} = \dfrac{V_1}{V_2}$

> [!important]
> $$\frac{Q_H}{T_H} + \frac{Q_C}{T_C} = 0$$

## 2ᵉ principe

- Impossible qu'une machine transforme $Q \to W$ **uniquement**.
- Impossible qu'une machine ne fasse que $Q_C \to Q_H$ sans $W_{in}$.
- Aucune machine ne peut avoir un $\eta >$ machine réversible avec les mêmes réservoirs thermiques.

## Entropie

Cycle de Carnot : $\displaystyle\oint \frac{\delta Q_{rév}}{T} = 0$

> [!important] On introduit
> $$dS = \frac{\delta Q_{rév}}{T}$$

Puisque $\Delta U = Q + W$ et $W_{rév} < W_{irrév}$ $\Rightarrow$ $Q_{rév} > Q_{irrév}$

$$\Rightarrow dS > \frac{\delta Q_{irrév}}{T} \qquad\qquad dS \geq \frac{\delta Q_{réel}}{T}$$

> [!important] Univers
> $$\Delta S \geq 0$$

### Plusieurs cas

**\* Détente isotherme réversible**

($\Delta U = 0 = Q + W \Rightarrow Q = -W$)
$$\int\frac{\delta Q_{rév}}{T} = \frac{Q_{rév}}{T} \qquad Q_{rév} = nRT\ln\frac{V_2}{V_1} \Rightarrow \boxed{\Delta S = nR\ln\frac{V_2}{V_1}}$$

**\* Détente adiabatique réversible**
$$\delta Q_{rév} = 0 \Rightarrow \boxed{\Delta S = 0}$$

**\* Isobare / Isochore**

$Q_{éch}$ = fonction d'état ($Q_P = \Delta H$, $Q_V = \Delta U$) $\Rightarrow$ **$Q_{rév} = Q_{irrév}$ !!**

$$\Delta S = \int\frac{\delta Q}{T} \qquad \delta Q = n\bar C_V\,dT \text{ ou } n\bar C_P\,dT$$

$$\Delta S = C_{V\,(P)}\ln\left(\frac{T_2}{T_1}\right)$$

- $\Delta S > 0$ : chauffage
- $\Delta S_{sys} < 0$ : refroidissement

**\* Changement de phase**

Si à $T$ et $P$ de changement de phase → réversible :
$$\Delta S = \frac{\delta Q_{rév}}{T} \xrightarrow{Q_P = \Delta H} \Delta S = \frac{\Delta_{chgt\,\phi}H}{T} = \frac{L}{T}$$

**\* Mélange de GP à $T$ et $P$ constantes**
$$\Delta S_{tot} = \sum_i \Delta S_i = \frac{Q_{rév,A}}{T} + \frac{Q_{rév,B}}{T} = n_A R\ln\frac{V_A + V_B}{V_A} + n_B R\ln\frac{V_A+V_B}{V_B}$$

## $\Delta S$ pour une transformation réelle ? (monotherme, …)

Remplacer la réaction irréversible par une $\Sigma$ de réactions réversibles :

```
État init. ──── irrév ────► État final
      \                        ▲
  Q1,rév                    Q2,rév
        ▼                    /
         ── Intermédiaire ──
```

- Transformation spontanée si $\Delta S_{univers} = \Delta S_{sys} + \Delta S_{ext} > 0$

---

$$dU = \delta Q_{éch} + \delta W = \delta Q_{rév} + \delta W_{rév} \quad (\text{« Hess »}) \quad\Rightarrow\quad \delta Q_{rév} = dU - \delta W_{rév}$$

$$\Delta S_{sys} = \int\frac{\delta Q_{rév}}{T} \qquad \text{mais} \qquad \Delta S_{ext} = -\frac{Q_{échangé}}{T} \quad \textbf{toujours}$$

**\* Isotherme** (réversible)
$$dU = \delta Q_{rév} + \delta W_{rév} = 0 \Rightarrow \delta Q_{rév} = -\delta W_{rév} = \boxed{P\,dV = \delta Q_{rév}} \quad \left(P = \tfrac{nRT}{V}\right)$$
$$\delta Q_{éch} = \delta Q_{rév}$$

**\* Monotherme** (non réversible)
$$dU = \delta Q_{éch} + \delta W = \delta Q_{rév} + \delta W_{rév} = 0$$
$$Q_{éch} = P_{ext}\,\Delta V \qquad \delta Q_{rév} = P\,dV \quad \left(P = \tfrac{nRT}{V}\right)$$

**\* Échange de chaleur**
$$dU = \delta Q_{éch} + \delta W = \delta Q_{rév} + \delta W_{rév} = n\bar C_V\,dT$$
$$\Rightarrow \delta Q_{rév} = dU - \delta W_{rév} = dH \qquad \boxed{\delta Q_{rév} = n\bar C_P\,dT}$$

**Adiabatique**
$$dU = \cancel{\delta Q_{éch}} + \delta W = \delta Q_{rév} + \delta W_{rév} = n\bar C_V\,dT$$
- réversible : $\delta Q_{éch} = \delta Q_{rév} = 0$
- irréversible : $Q_{éch} = 0$, $Q_{rév} \neq 0$ → chemin équivalent

## Création irréversible d'entropie

Puisque $dS_{sys} \geq \dfrac{\delta Q_{réel\,échangée}}{T}$, le $>$, venant d'une transformation irréversible, signifie que $\Delta S$ ne peut pas venir uniquement d'un échange de $Q$.

→ L'entropie peut varier pour 2 raisons :
- échange sys ↔ ext
- création d'entropie

$$\Rightarrow \boxed{dS = \delta_e S + \delta_i S}$$

- $\delta_e S$ : échange de $S$ avec l'extérieur $= -\delta S_{ext} = \dfrac{\delta Q_{irrév\,(échangée)}}{T}$
- $\delta_i S$ : création irréversible de $S$ dans le système, $\Delta_i S = \dfrac{Q_{rév} - Q_{irrév}}{T}$

> [!tip] Rappel
> Si transformation réversible : $\delta Q_{irrév} = \delta Q_{rév} \Rightarrow \delta_i S = 0$

$$\Delta S_{univers} = \Delta_i S \geq 0$$

## 3ᵉ principe : $S = 0$ pour un corps pur à 0 K

$$S(T) = \int_0^T n\frac{\bar C_P}{T}\,dT \qquad \bar C_P = f(T) \qquad (\text{chauffage d'un corps pur à } P \text{ cste})$$

Avec les changements de phase :
$$S(T) = \int_0^{T_{fus}} n\frac{\bar C_P}{T}\,dT + \frac{\Delta_{fus}H}{T_{fus}} + \dots$$

### Diagramme $T$-$S$

> [!note] Schéma
> L'aire sous la courbe dans le diagramme $T$-$S$ représente la chaleur $Q$ :
> $$\int \delta Q_{rév} = \int T\,dS$$

→ **Cycle de Carnot** : en $P$-$V$, cycle entre deux isothermes et deux adiabatiques ; en $T$-$S$, c'est un **rectangle** (a : $T_H$ en haut, b : verticale à droite, c : $T_C$ en bas, d : verticale à gauche). Pour un réfrigérateur/pompe à chaleur, le cycle est parcouru dans l'autre sens.

$$COP_{réfrig} = \frac{Q_C}{W} = \frac{-1}{1 + \frac{Q_H}{Q_C}} = \frac{T_C}{T_H - T_C}$$

$$COP_{pompe\ à\ chaleur} = \frac{-Q_H}{W} = \frac{1}{1 + \frac{Q_C}{Q_H}} = \frac{1}{1 - \frac{T_C}{T_H}}$$

### Entropie standard de réaction

> [!important]
> $$\Delta_r S^\circ_T = \sum \nu_i\,\bar S^\circ_{i,T}$$

$$\Delta_r S^\circ_T = \Delta_r S^\circ_{298} + \int_{298}^T \frac{\Delta_r C_P}{T}\,dT$$

---

# 4) Enthalpie libre

→ Définir la spontanéité d'une réaction avec des variables **internes** au système.

**Intro**

$$\delta Q_P = dH_{sys} = -dH_{ext} \qquad dS_{ext} = \frac{dH_{ext}}{T} = -\frac{dH_{sys}}{T}$$

Équilibre : $dS_{univers} = dS_{sys} + dS_{ext} = 0 \Rightarrow dS_{sys} - \dfrac{dH_{sys}}{T} = 0$

$$dG \equiv dH_{sys} - T\,dS_{sys} \leq 0 \quad\leftarrow \text{condition de spontanéité}$$

> [!important] Condition de spontanéité : $dG \leq 0$
> - $< 0$ : spontanée, irréversible
> - $= 0$ : équilibre, réversible

> [!important] Fonction d'état
> $$G = H - TS$$
> $$\Delta G = \Delta H - T\,\Delta S \quad (T \text{ constante})$$

> [!note] Schéma
> Au cours du temps, $S$ croît vers un maximum et $G$ décroît vers un minimum.

### Réaction spontanée ?

| $\Delta H$ | $\Delta S$ | Résultat |
|---|---|---|
| $< 0$ | $> 0$ | Spontanée $\forall T$ |
| $> 0$ | $< 0$ | Non spontanée $\forall T$ |
| $> 0$ | $> 0$ | Dépend de $T$ |
| $< 0$ | $< 0$ | Dépend de $T$ |

## Combinaison des 1ᵉʳ et 2ᵉ principes

$$dU = \delta Q_{irrév} + \delta W_{irrév} = T\,dS - T\delta_i S + W_{utile} - P_{ext}\,dV$$

avec $dS = \dfrac{\delta Q_{rév}}{T} = \delta_e S + \delta_i S$, où $\delta_e S = \dfrac{\delta Q_{irrév}}{T}$

**\* Transformation réversible** ($dS = 0$, $\delta_i S = 0$, il n'y a que $W_{utile}$)
$$dG_{T,P} = \delta W_{utile\,T,P}$$

**\* Irréversible chimique**
$$dG_{T,P} < \delta W_{utile,\,irrév}$$

## Enthalpie libre de réaction

$$\Delta_r G^\circ_{T,P} = \sum \nu_i\,\bar G^\circ_{i,T,P} = \Delta_r H^\circ_{T,P} - T\,\Delta_r S^\circ_{T,P}$$

avec
$$\Delta_r H^\circ_T = \Delta_r H^\circ_{298} + \int \Delta_r C_P\,dT \qquad \Delta_r S^\circ_T = \Delta_r S^\circ_{298} + \int \frac{\Delta_r C_P}{T}\,dT$$

> [!important]
> $$\Delta_r G_T = \Delta_r G^\circ_T + RT\ln\Pi \qquad (\Pi : \text{quotient de réaction})$$

**Formation**
$$\Delta_f G^\circ = \Delta_f H^\circ - T\,\Delta_f S^\circ \quad\Rightarrow\quad \Delta_r G^\circ_T = \sum \nu_i\,\Delta_f G^\circ_{i,T}$$

## Équations de Gibbs

À partir des équations fondamentales :
$$\Delta U = Q + W = Q_{rév} + W_{rév} = T\,dS - P\,dV + (\delta W_{utile} - \delta_i S)$$

$$\begin{cases}
\Delta H = \Delta U + \Delta(PV) \\
\Delta G = \Delta H - \Delta(TS) \\
\Delta A = \Delta U - \Delta(TS) \quad (\text{énergie libre})
\end{cases}$$

→ Transformation **mécaniquement** réversible ($P_{ext} = P_{sys}$), $T$, $P$ constantes :

$$\begin{cases}
dU = (T\,dS - P\,dV) + (\delta W_{utile} - T\delta_i S) \\
dH = (T\,dS + V\,dP) + (\delta W_{utile} - T\delta_i S) \\
dG = (V\,dP - S\,dT) + (\delta W_{utile} - T\delta_i S) \\
dA = (-P\,dV - S\,dT) + (\delta W_{utile} - T\delta_i S)
\end{cases}$$

Le terme $-T\delta_i S$ traduit l'irréversibilité chimique.

> [!tip] NB
> Si totalement réversible ou à l'équilibre : $\delta_i S = 0$

### Signification physique des dérivées partielles des fonctions d'état

« Comment varie $G$ par rapport à $T$ à $P$ constante ? » → Permet d'exprimer des choses difficilement accessibles en des grandeurs simples.

**Enthalpie libre**
$$dG = \left(\frac{\partial G}{\partial P}\right)_T dP + \left(\frac{\partial G}{\partial T}\right)_P dT \quad\text{et Gibbs : } dG = V\,dP - S\,dT$$

$$\iff \left(\frac{\partial G}{\partial P}\right)_T = V \qquad \left(\frac{\partial G}{\partial T}\right)_P = -S$$

> [!note] Schéma
> $G(P)$ croissante de pente $V$ ; $G(T)$ décroissante de pente $-S$.

**Énergie interne**
$$\text{Gibbs : } dU = T\,dS - P\,dV \quad\text{et}\quad dU = \left(\frac{\partial U}{\partial S}\right)_V dS + \left(\frac{\partial U}{\partial V}\right)_S dV$$

$$\left(\frac{\partial U}{\partial S}\right)_V = T \qquad \left(\frac{\partial U}{\partial V}\right)_S = -P$$

## Évolution de $G$ avec la pression

$$\text{Gibbs : } d\bar G = \bar V\,dP - \bar S\,dT \qquad T \text{ cste : } d\bar G = \bar V\,dP$$

→ Gaz parfaits : $dG = nRT\dfrac{dP}{P} \Rightarrow \Delta G = nRT\ln\dfrac{P_2}{P_1}$

$$\Rightarrow G_{T,P} = G^\circ_T + RT\ln P = G^\circ_T + RT\ln\frac{P}{P_0}\quad (P_0 = 1)$$

> [!important]
> $$\bar G_{i,T,P} = \bar G^\circ_{i,T} + RT\ln p_i$$

## Variation de $G$ pour une réaction chimique

$$G = f(T, P, \xi) = f(T, P, n_1, n_2, n_3, \dots)$$

$$\Rightarrow dG = \left(\frac{\partial G}{\partial T}\right)_{P,n_i} dT + \left(\frac{\partial G}{\partial P}\right)_{T,n_i} dP + \sum\left(\frac{\partial G}{\partial n_i}\right)_{T,P} dn_i$$

où $\left(\frac{\partial G}{\partial n_i}\right)_{T,P} = \mu_i$ : **potentiel chimique** de $i$.

$$\text{Gibbs : } dG = -S\,dT + V\,dP - T\delta_i S$$

$$\Rightarrow dG = -S\,dT + V\,dP + \sum \mu_i\,dn_i \qquad (dn_i = \nu_i\,d\xi \Rightarrow \textstyle\sum \nu_i\mu_i\,d\xi)$$

> [!important]
> $$dG = -S\,dT + V\,dP + \Delta_r G\,d\xi \qquad \left(\frac{\partial G}{\partial \xi}\right)_{T,P} = \Delta_r G$$

Réaction chimique à $T$, $P$ constantes :

> [!important]
> $$dG_{T,P} = -T\delta_i S = \underbrace{\sum \nu_i\mu_i}_{\Delta_r G}\,d\xi$$

## Potentiel chimique $\mu_i$

$$\mu_i = \left(\frac{\partial G}{\partial n_i}\right)_{T,P,n_j}$$

Puisque $dG = \left(\frac{\partial G}{\partial T}\right)_{P,n_i} dT + \left(\frac{\partial G}{\partial P}\right)_{T,n_i} dP + \sum \nu_i\mu_i\,dn_i$

$T$, $P$ constantes $\Rightarrow dG = \sum \nu_i\mu_i\,dn_i = \sum \bar G_i\,dn_i$

> [!important]
> $$\mu_i = \bar G_i = \left(\frac{\partial G}{\partial n_i}\right)_{T,P}$$
> Enthalpie libre molaire partielle.
>
> ⚠️ pour des corps purs isolés (GP par ex.)

$$\sum \nu_i\mu_i = \Delta_r G = \sum \nu_i\bar G_i = \sum \nu_i(\bar H_i - T\bar S_i)$$

## Évolution d'une réaction chimique

**\* Minimisation de $G$**

$$dG_{T,P} = \Delta_r G_{T,P}\,d\xi < 0 \quad (\text{condition pour spontanée})$$

- $\Delta_r G < 0$ : réaction directe spontanée →
- $\Delta_r G > 0$ : réaction inverse spontanée ←

> [!tip] Rappel
> $\Delta_r G = G_{prod\ à\ \xi} - G_{réact\ à\ \xi}$

> [!note] Schéma
> $G(\xi)$ est une courbe en cuvette : la pente vaut $\Delta_r G$ et le minimum (tangente horizontale) correspond à l'équilibre.

**\* À l'équilibre**
$$\Delta_r G_{T,P} = \sum \nu_i\mu_i = 0$$

Pour des GP : $\mu_i = \left(\dfrac{\partial G}{\partial n_i}\right)_{T,P,n_{j\neq i}} = \bar G_i$
$$\Rightarrow \Delta_r G_{T,P} = \sum \nu_i\bar G_i = 0$$

> [!note] Schémas
> - $\Sigma G_{prod}$ croît et $\Sigma G_{réact}$ décroît avec $\xi$ : elles se croisent à l'équilibre.
> - $G(\xi)$ de $\xi = 0$ à $\xi = 1$, l'écart entre les extrémités valant $\Delta G^\circ$ : plus $\Delta G^\circ \ll 0$, plus $\xi \to 1$.
>
> ⚠️ $\Delta G^\circ < 0 \not\Rightarrow \xi = 1$

## Expression de $\Delta_r G$ pour des réactions de GP

$$\Delta_r G = \sum \nu_i\bar G_i \qquad \text{avec } \bar G_{i,T,P} = \bar G^\circ_{i,T} + RT\ln p_i$$

Pour $aA + bB \to mM + nN$ :

> [!important]
> $$\Delta_r G_{T,P} = \Delta_r G^\circ_T + RT\ln\Pi \qquad \Pi = \frac{[M]^m[N]^n}{[A]^a[B]^b} \ (\text{quotient de réaction})$$

**Équilibre** : $\Delta_r G_{T,P} = 0$ ($\Pi = K_P$ à l'équilibre)
$$\iff \Delta_r G^\circ_T = -RT\ln K_P$$

> [!important]
> $$K_P = e^{-\frac{\Delta_r G^\circ}{RT}}$$

→ **Prévision du sens de l'évolution**

$$\Pi = \frac{[M]^m[N]^n}{[A]^a[B]^b} \qquad K = \frac{[M]^m_{éq}[N]^n_{éq}}{[A]^a_{éq}[B]^b_{éq}} \qquad \text{et} \quad \Delta_r G_\xi = RT\ln\frac{\Pi_\xi}{K}$$

| | $\Delta_r G$ | Sens |
|---|---|---|
| $\Pi < K$ | $< 0$ | spontanée → |
| $\Pi = K$ | $= 0$ | équilibre |
| $\Pi > K$ | $> 0$ | inverse ← |

## Effet de la température

**Loi de Van't Hoff**
$$\frac{d\ln K}{dT} = \frac{\Delta_r H^\circ}{RT^2} \iff \frac{d\ln K}{d\left(\frac{1}{T}\right)} = -\frac{\Delta_r H^\circ}{R}$$

$$\rightarrow \ln\frac{K_2}{K_1} = \frac{\Delta_r H^\circ}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right) = \frac{\Delta_r H^\circ}{R}\cdot\frac{T_2 - T_1}{T_1T_2} \qquad \text{si } \Delta_r H^\circ \approx \text{cste sur } \Delta T$$

- $\Delta_r H^\circ > 0$ : endothermique, $T_2 > T_1 \Rightarrow K_2 > K_1$
- $\Delta_r H^\circ < 0$ : exothermique, $T_2 > T_1 \Rightarrow K_2 < K_1$
- $\Delta_r H^\circ = 0$ : $K_2 = K_1\ \forall T$

## Piles

$$\text{Gibbs : } dG = -S\,dT + V\,dP - T\delta_i S + \delta W_{élec}$$
$$\text{et } dG = -S\,dT + V\,dP + \Delta_r G\,d\xi$$

$T$, $P$ constantes, + **réversibles** :
$$\Rightarrow dG = \Delta_r G\,d\xi = \delta W_{élec,\,rév}$$

$$\delta W_{élec} = \Delta\mathcal{E}\,dq = \Delta_r G\,d\xi \quad\Rightarrow\quad -nF\,\Delta\mathcal{E}^\circ_{T,P} = \Delta_r G^\circ_{T,P}$$

$$\rightarrow \ln K_T = \frac{nF}{RT}\,\Delta\mathcal{E}^\circ_T$$

> [!important] Nernst
> $$\Delta\mathcal{E} = \Delta\mathcal{E}^\circ - \frac{RT}{nF}\ln\frac{[\text{Red}_1]^c[\text{Ox}_2]^d}{[\text{Ox}_1]^a[\text{Red}_2]^b}$$

---

# 5) Potentiel chimique — Transformations, équilibres & diagrammes de phase

## \* Variance $v$

$v$ = nombre de **variables indépendantes à fixer** pour définir totalement l'état thermodynamique d'un système = nombre de degrés de liberté.

> [!important]
> $$v = C_{ind} + 2 - \varphi$$
> - $C_{ind}$ : constituants indépendants
> - $\varphi$ : phases
> - $2$ : $T$, $P$

$$C_{ind} = N - k - r$$
- $N$ : constituants
- $k$ : équilibres chimiques indépendants
- $r$ : conditions supplémentaires

## Changement de phase L-V d'une substance pure

| État | | Exemple |
|---|---|---|
| a) Liquide comprimé (= sous-refroidi) | encore loin de se vaporiser | eau à 20 °C |
| b) Liquide saturé | juste à la limite de se vaporiser | eau à 100 °C |
| c) Ébullition (L & V) | | |
| d) Vapeur saturée | juste à la limite de se recondenser | vapeur d'eau à 100 °C |
| e) Vapeur surchauffée | encore loin de se recondenser | vapeur d'eau à 300 °C |

→ $T_{sat}$ & $P_{sat}$ (de saturation)

$$K_P = P = e^{-\frac{\Delta_r G^\circ}{RT}} = e^{\frac{\Delta_{vap}S^\circ}{R}}\cdot e^{-\frac{\Delta_{vap}H^\circ}{RT}}$$

$K_P = P$ car un seul composé gazeux.

### \* Diagramme $T$-$V$

> [!note] Schéma
> Axes $T$ en fonction de $V$ [m³/kg]. La **courbe de saturation** (en cloche) a pour sommet le **point critique**. À gauche : liquide (L), sous la cloche : mélange L-V saturé, à droite : vapeur (V). Les isobares $P_1 < P_2 < P_3 < P_{cr}$ traversent la cloche par un palier horizontal (b → c → d) ; le trajet a → b → c → d → e est une évolution réversible à $P$ constante.

### \* Diagramme $P$-$V$

> [!note] Schéma
> Axes $P$ en fonction de $V$ [m³/kg]. Même cloche de saturation avec le point critique au sommet : liquide comprimé à gauche, L-V au milieu, vapeur à droite. Les isothermes présentent un palier horizontal sous la cloche.

### \* Diagramme $P$-$T$

> [!note] Schéma
> Trois domaines : **solide** ($v = 2$), **liquide** ($v = 2$) et **vapeur** ($v = 2$). Les courbes de **fusion**, **vaporisation** et sublimation ont $v = 1$ et se rejoignent au **point triple** ($v = 0$). La courbe de fusion est dessinée avec une pente positive (et en pointillé une pente négative, cas de l'eau).

## Équilibre entre 2 phases d'un corps pur

> [!tip] Rappel
> $\mu_i = \left(\dfrac{\partial G}{\partial n_i}\right)_{T,P,n_j}$

Phases $\alpha$ et $\beta$, $T$ & $P$ fixées :
$$dG = dG_\alpha + dG_\beta = \left(\frac{\partial G_\alpha}{\partial n_\alpha}\right)dn_\alpha + \left(\frac{\partial G_\beta}{\partial n_\beta}\right)dn_\beta = \mu_\alpha\,dn_\alpha + \mu_\beta\,dn_\beta, \quad\text{mais } dn_\alpha = -dn_\beta$$

$$\rightarrow dG = (\mu_\alpha - \mu_\beta)\,dn_\alpha$$

> [!important] Équilibre
> $$\mu_\alpha = \mu_\beta$$
> - $\mu_\alpha > \mu_\beta$ : $\alpha \to \beta$
> - $\mu_\alpha < \mu_\beta$ : $\alpha \leftarrow \beta$

## Équilibre L-V pour une solution binaire

$$x_{iL} = \frac{n_{iL}}{\sum n_{iL}} \qquad x_{iV} = \frac{n_{iV}}{\sum n_{iV}}$$

$$\begin{cases} x_{1L} + x_{2L} = 1 \\ x_{1V} + x_{2V} = 1 \end{cases} \qquad \text{Équilibre L-V : } \begin{cases}\mu_{1L} = \mu_{1V} \\ \mu_{2L} = \mu_{2V}\end{cases}$$

## Diagrammes de phases des systèmes binaires L-V

- 6 variables : $T$, $P$, $x_{iL}$ & $x_{iV}$ ($i = 1, 2$)
- 4 liaisons : $x_{1L} + x_{2L} = 1$, $x_{1V} + x_{2V} = 1$, $\mu_{1L} = \mu_{1V}$, $\mu_{2L} = \mu_{2V}$

→ $v = 2$

Prenons $T$ & $P$ comme paramètres indépendants → $x_{2L} = f(T, P)$, $x_{2V} = g(T, P)$

$\Rightarrow$ diagrammes d'équilibres **isobares** ou **isothermes**.

**\* Solution liquide idéale**

> [!important]
> $$\mu_{iL}(T, P, x_i) \approx \mu^*_{iL}(T) + RT\ln x_{iL}$$

→ Solution parfaite = solution idéale quel que soit $x_{iL}$ ($0 \leq x_{iL} \leq 1$)

## Loi de Raoult

- Équilibre : $\mu_{iL} = \mu_{iV} \iff \mu^*_{iL} + RT\ln x_{iL} = \mu^\circ_{iV} + RT\ln\dfrac{P_i}{P^\circ}$
- Si $A_i$ pur : $x_{iL} = 1 \Rightarrow \mu^*_{iL} = \mu^\circ_{iV} + RT\ln\dfrac{P_i^*}{P^\circ}$

> [!important]
> $$P_i = x_{iL}\,P_i^*$$
> - $P_i^*$ : pression de vapeur saturante
> - $P_i$ : pression (partielle) de $i$

> [!tip] Rappel Dalton
> $P_i = x_{iV}\,P_T$, $\quad P_T = \sum P_i$
> $$\Rightarrow P_T = P_1 + P_2 = x_{1L}P_1^* + x_{2L}P_2^* \qquad (x_{1L} = 1 - x_{2L})$$

## Courbe d'ébullition (d'un mélange binaire)

Donne la composition de la **phase liquide**.

> [!important]
> $$P_T(x_{2L}) = x_{2L}\,(P_2^* - P_1^*) + P_1^* \qquad (*)$$

## Courbe de rosée

Donne la composition de la **phase vapeur**.

Dalton : $P_2 = x_{2V}P_T$
$$\rightarrow x_{2L}P_2^* = x_{2V}P_T \quad\text{et}\quad x_{2V} = x_{2L}\frac{P_2^*}{P_T} \xrightarrow{(*)} $$

> [!important]
> $$x_{2V} = \frac{P_T - P_1^*}{P_2^* - P_1^*}\cdot\frac{P_2^*}{P_T}$$
> et $P_T(x_{2V})$ = courbe de rosée :
> $$P_T(x_{2V}) = \frac{P_1^*P_2^*}{P_2^* - x_{2V}(P_2^* - P_1^*)}$$

### Diagramme isotherme

> [!note] Schéma
> Axes $P$ en fonction de $x_2$ (de 0 à 1), entre $P_1^*$ (à $x_2 = 0$) et $P_2^*$ (à $x_2 = 1$).
> - **Ébullition** : droite du haut ; au-dessus, liquide L ($v = 2$).
> - **Rosée** : courbe du bas ; en dessous, vapeur V ($v = 2$).
> - Entre les deux : L + V ($v = 1$). Un palier horizontal relie $x_{2L}$ (composition du liquide restant, sur la courbe d'ébullition) à $x_{2V}$ (composition de la goutte de vapeur qui s'échappe, sur la courbe de rosée).

## Théorème des moments chimiques

$$n_L = n_T\cdot\frac{\overline{EV}}{\overline{LV}} \qquad n_V = n_T\cdot\frac{\overline{LE}}{\overline{LV}}$$

- $n_V$ et $n_L$ : nombre total de moles en phase L ou V
- $n_T$ : nombre total de moles dans le mélange
- $E$ : point représentatif du mélange sur le segment horizontal $L$-$V$ (entre les deux courbes)

## Diagramme de phase isobare

> [!warning]
> Les régions L & V, ainsi que les 2 courbes, sont **inversées** par rapport au diagramme isotherme.

> [!note] Schéma
> Axes $T$ en fonction de $x_2$, entre $T_1^{éb}$ (à $x_2 = 0$) et $T_2^{éb}$ (à $x_2 = 1$). En haut : V ; courbe de **rosée** au-dessus, courbe d'**ébullition** en dessous, LV entre les deux ; en bas : L.

> [!tip] NB
> V toujours plus riche que L en le composé le plus volatil.

> [!warning] Règle du miroir
> $T_1^{éb} < T_2^{éb} \Rightarrow P_1^* > P_2^*$
>
> Le composé le plus volatil a une $P^*$ plus grande.

## Stabilité des phases

**\* En fonction de $T$**
$$\left(\frac{\partial G}{\partial T}\right)_P = -S \Rightarrow \left(\frac{\partial\mu}{\partial T}\right)_P = -\bar S < 0$$
$$\bar S_{(s)} < \bar S_{(l)} < \bar S_{(g)}$$

> [!note] Schéma
> $\mu(T)$ pour S, L et V : droites décroissantes de pentes de plus en plus raides ($-\bar S$). La phase stable est celle de $\mu$ minimal : solide stable jusqu'à $T_{fus}$, liquide stable entre $T_{fus}$ et $T_{éb}$, vapeur stable au-delà.

**\* En fonction de $P$**
$$\left(\frac{\partial G}{\partial P}\right)_T = V \Rightarrow \left(\frac{\partial\mu}{\partial P}\right)_T = \bar V > 0$$

> [!note] Schéma
> Quand $P$ augmente, les courbes $\mu(T)$ montent ; si $\bar V_{(l)} > \bar V_{(s)}$, celle du liquide monte plus, donc $T_{fus}$ augmente.

## Position des frontières de phase

- Équation des frontières : $\mu_\alpha = \mu_\beta$ (à $T$, $P$ fixées). Équilibre : min de $G$, $dG = 0$.
- Pentes des frontières (par rapport à $dP$ et $dT$) : de $a \to b$ : $dP$, $dT$ et $\mu_{\alpha,a} = \mu_{\beta,a}$, $\mu_{\alpha,b} = \mu_{\beta,b}$

$$\Rightarrow d\mu_\alpha = d\mu_\beta \qquad \text{Gibbs : } d\bar G = -\bar S\,dT + \bar V\,dP$$

> [!important] Clapeyron
> $$\frac{dP}{dT} = \frac{\Delta_{\alpha\to\beta}S}{\Delta_{\alpha\to\beta}V} = \frac{\bar S_\beta - \bar S_\alpha}{\bar V_\beta - \bar V_\alpha}$$

→ **Frontière S-L**
$$\frac{dP}{dT} = \frac{\Delta_{fus}H}{T\,\Delta_{fus}V} = \frac{\Delta_{fus}S}{\Delta_{fus}V}$$

$\Delta V \ll \Rightarrow$ pente $\gg$

> [!note] Schéma
> Diagramme $P$-$T$ : frontière S-L quasi verticale, de pente positive si $\Delta H > 0$ et $\Delta_{fus}V > 0$ (S à gauche, L à droite).

→ **Frontière L-V**
$$\frac{dP}{dT} = \frac{\Delta_{vap}H}{T\,\Delta_{vap}V} \qquad (\Delta_{vap}H > 0,\ \Delta_{vap}V > 0)$$

$\Delta V \gg \Rightarrow \dfrac{dP}{dT}$ plus petit que pour une frontière S-L.

> [!note] Schéma
> Diagramme $P$-$T$ : frontière L-V croissante et convexe (L au-dessus, V en dessous).

Si GP :
$$\frac{dP}{dT} = \frac{\Delta_{vap}H}{T\left(\frac{RT}{P}\right)} \rightarrow$$

> [!important] Clausius-Clapeyron
> $$\frac{d\ln P}{dT} = \frac{\Delta_{vap}H}{RT^2}$$

→ **Frontière S-G**
$$\frac{dP}{dT} = \frac{\Delta_{sub}H}{T\,\Delta_{sub}V}$$

$$\begin{cases} \Delta_{sub}H = \Delta_{vap}H + \Delta_{fus}H > \Delta_{vap}H \\ \Delta_{sub}V \approx \Delta_{vap}V \end{cases}$$

> [!note] Schéma
> Diagramme $P$-$T$ : la frontière S-V est plus pentue que la frontière L-V ; elles se rejoignent au point triple, d'où part la frontière S-L quasi verticale.

## Propriétés colligatives des solutions

Propriétés des solutions diluées qui dépendent du **nombre de particules** et pas de leur nature. Dues à la présence d'un soluté :
- ↘ point de fusion
- ↗ point d'ébullition
- ↘ tension de vapeur
- osmose

> [!note] Schéma
> $\mu(T)$ : la droite du liquide est abaissée par le soluté (solide et vapeur inchangés), donc elle coupe celle du solide à une $T_{fus}$ plus basse et celle de la vapeur à une $T_{éb}$ plus haute.

**Hypothèses** :
- soluté non volatil → absent de la phase gaz
- soluté non dissous dans le solide

### 1) ↘ Tension de vapeur

$A$ = solvant →
$$\begin{cases} \varphi\ \text{liq.} : \mu_{AL} = \mu^\circ_{AL} + RT\ln x_A \\ \varphi\ \text{V} : \mu_{AV} = \mu^\circ_{AV} + RT\ln P_A \end{cases}$$

**Équilibre**
- $A$ pur : $\mu^\circ_{AL} = \mu^\circ_{AV} + RT\ln P_A$
- Avec soluté : $\underbrace{\mu^\circ_{AL} + RT\ln x_A}_{<\ \mu^\circ_{AL}} = \mu^\circ_{AV} + RT\ln P_A \Rightarrow P_A < P_{A\ pur}$

> [!important]
> $$P_{A\ \text{avec soluté}} < P_{A\ \text{pur}}$$

### 2) Osmose

- Corps pur : $\left(\dfrac{\partial\mu}{\partial P}\right)_T = \bar V > 0$
- Solution idéale : $\mu_{iL} \approx \mu^\circ_{iL} + RT\ln x_i$
- Hypothèse : $\mu^*_{iL} \approx \mu^\circ_{iL}$ ($*$ : composé pur)

→ En réalité : $\mu_{iL} = \mu^*_{iL} + RT\ln x_i$

## Équilibres binaires S-L

- $P$ quasi sans influence → diagrammes **isobares** uniquement
- **Liquidus** : début de solidification du mélange liquide
- **Solidus** : début de fusion du mélange solide

**Si ∃ miscibilité totale à l'état solide & solution idéale**

> [!note] Schéma
> Axes $T$ en fonction de $x_2$, entre $T_1^{fus}$ et $T_2^{fus}$. En haut : L ; en bas : S ; entre le **liquidus** (courbe du haut) et le **solidus** (courbe du bas) : S + L. Même forme en fuseau que le diagramme isobare L-V.

### Théorème des moments chimiques

$$m_\ell = m_0\,\frac{\overline{SE}}{\overline{SL}} \qquad m_s = m_0\,\frac{\overline{EL}}{\overline{SL}}$$

$m_\ell$, $m_s$ : masse totale de L / S. $E$ est le point représentatif du mélange sur le segment horizontal $L$ (sur le liquidus) – $S$ (sur le solidus).

### Équilibre L-S

- Solution solide idéale : $\mu_{iS}(T) = \mu^\circ_{iS}(T) + RT\ln x_{iS}$
- Équilibre : $\mu_{iS} = \mu_{iL}$
- Équations implicites d'un liquidus & solidus :

Van't Hoff : $\dfrac{d\ln K}{dT} = \dfrac{\Delta_{fus}H_i}{RT^2}$ avec $K = \dfrac{x_{iL}}{x_{iS}}$

$$\ln\frac{x_{iL}}{x_{iS}} = \frac{\Delta_{fus}H_i}{R}\left(\frac{1}{T_{fus,i}} - \frac{1}{T}\right)$$

Binaire →
$$\begin{cases}
\ln\dfrac{x_{2L}}{x_{2S}} = \dfrac{\Delta_{fus}H^\circ}{R}\left(\dfrac{1}{T_{fus,2}} - \dfrac{1}{T}\right) \\[2ex]
\ln\dfrac{1 - x_{2L}}{1 - x_{2S}} = \dfrac{\Delta_{fus}H^\circ}{R}\left(\dfrac{1}{T_{fus,1}} - \dfrac{1}{T}\right)
\end{cases}$$

> [!warning] NB : solides hétéromorphes
> $A$ pur & $B$ pur → $x_{iS} = 1$

**\* Miscibilité totale & solution non idéale**

> [!note] Schéma
> Deux fuseaux L + S qui se rejoignent en un point de minimum (azéotrope) au milieu : L au-dessus, S en dessous.

**\* Immiscibilité totale à l'état solide** → création d'un **eutectique**

> [!note] Schéma
> Axes $T$ en fonction de $x_2$. Deux branches de **liquidus** descendent depuis les $T_{fus}$ des corps purs et se rejoignent au point **eutectique $E$**. Au-dessus : L ; entre chaque liquidus et l'horizontale eutectique : L + S ; sous l'horizontale eutectique : S.
> - **Solidus** = composition du solide formé : $x_{iS} = 1$ car non dissous (ce sont les verticales des bords et l'horizontale passant par $E$).
> - En refroidissant un liquide (flèche verticale), le solide pur apparaît en touchant le liquidus ; le palier horizontal relie alors le solide $S$ (bord) au liquide $L$ (sur le liquidus).
