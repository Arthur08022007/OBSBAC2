# Équation de Clapeyron

## Démonstration

Sur la frontière entre deux phases $\alpha$ et $\beta$ d'un corps pur, $\mu_\alpha(P,T) = \mu_\beta(P,T)$, ce qui définit une courbe $P = f(T)$. Si on se déplace le long de la frontière de $(T,P)$ à $(T + dT, P + dP)$, l'égalité reste vraie, donc $d\mu_\alpha = d\mu_\beta$. Avec $d\mu = -S_m\,dT + V_m\,dP$ ([[Équations de Gibbs]]) :

$$-S_\alpha\,dT + V_\alpha\,dP = -S_\beta\,dT + V_\beta\,dP$$

$$\boxed{\frac{dP}{dT} = \frac{\Delta S}{\Delta V} = \frac{\Delta H}{T\,\Delta V}}$$

puisque, à l'équilibre de phases, $\Delta S = \Delta H/T$.

## Frontière solide-liquide

$$\frac{dP}{dT} = \frac{\Delta_{fus}H}{T\,\Delta_{fus}V}$$

$\Delta_{fus}H > 0$ et $\Delta_{fus}V = V(\ell) - V(s)$ est **faible**, donc la pente est **très forte** (courbe presque verticale).

- En général, $\Delta_{fus}V > 0$ : pente positive.
- **Eau** : $\Delta_{fus}V < 0$ (la glace flotte) : pente négative, la glace fond sous pression.

## Frontière liquide-vapeur

$$\frac{dP}{dT} = \frac{\Delta_{vap}H}{T\,\Delta_{vap}V}$$

$\Delta_{vap}H > 0$ et $\Delta_{vap}V \approx V(g)$ est grand : pente positive, plus faible que S-L. Donc $(dT/dP)_{L\text{-}V} \gg (dT/dP)_{S\text{-}L}$ : la température d'ébullition est bien plus sensible à la pression que la température de fusion.

### Clausius-Clapeyron

Si on néglige $V(\ell)$ devant $V(g)$ et que le gaz est parfait, $\Delta_{vap}V \approx RT/P$ (par mole) :

$$\boxed{\frac{d\ln P}{dT} = \frac{\Delta_{vap}H}{RT^2}}$$

C'est la même forme que [[Effet de la température - van't Hoff|van't Hoff]] (normal : $K_P = P_{sat}$). Avec $\Delta_{vap}H$ constant :

$$\ln\frac{P_2}{P_1} = -\frac{\Delta_{vap}H}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)$$

## Frontière solide-vapeur

$$\frac{dP}{dT} = \frac{\Delta_{sub}H}{T\,\Delta_{sub}V}, \qquad \Delta_{sub}H = \Delta_{fus}H + \Delta_{vap}H$$

Près du point triple, $\Delta_{sub}V \approx \Delta_{vap}V$ et $\Delta_{sub}H > \Delta_{vap}H$, donc la courbe de sublimation est **plus pentue** que celle de vaporisation. Clausius-Clapeyron s'applique aussi avec $\Delta_{sub}H$.

## Méthode type

1. Identifier la transition et prendre $\Delta H$ et $\Delta V$ **molaires** (ou massiques, mais les deux de la même façon).
2. S-L : $\Delta P \approx \dfrac{\Delta_{fus}H}{\Delta_{fus}V}\ln\dfrac{T_2}{T_1}$ (ou $\approx\dfrac{\Delta_{fus}H}{T\Delta_{fus}V}\Delta T$ pour un petit écart).
3. L-V ou S-V : Clausius-Clapeyron intégrée.

## Pièges

- Unités : $\Delta H$ en J mol⁻¹, $\Delta V$ en m³ mol⁻¹, $P$ en Pa.
- Clausius-Clapeyron ne vaut pas près du point critique (gaz non parfait, $V(\ell)$ non négligeable).
