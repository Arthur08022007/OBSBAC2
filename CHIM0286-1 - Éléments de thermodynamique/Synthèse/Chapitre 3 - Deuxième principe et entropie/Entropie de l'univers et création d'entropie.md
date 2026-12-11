# Entropie de l'univers et création d'entropie

## Critère de spontanéité

L'univers (système + milieu extérieur) est isolé. Le deuxième principe s'écrit :

$$\boxed{\Delta S_{univers} = \Delta S_{syst} + \Delta S_{ext} \ge 0}$$

- $> 0$ : évolution spontanée (irréversible) ;
- $= 0$ : évolution réversible ou équilibre.

$\Delta S_{syst}$ peut être **négatif** pour une transformation spontanée, à condition que $\Delta S_{ext}$ compense. Exemple : la congélation spontanée de l'eau à $-4\,°C$ sous 1 atm a $\Delta S_{syst} < 0$ mais $\Delta S_{ext} > 0$, et $\Delta S_{univers} > 0$.

## Entropie du milieu extérieur

Le milieu extérieur est un thermostat à $T$ constante qui fonctionne **toujours réversiblement**. Il reçoit la chaleur cédée par le système, $Q_{ext} = -Q_{réel,syst}$, donc

$$\Delta S_{ext} = -\frac{Q_{réel,syst}}{T}$$

### Transformation réversible isotherme

$$\Delta S_{syst} = \frac{Q_{rév}}{T}, \quad \Delta S_{ext} = -\frac{Q_{rév}}{T} \quad\Rightarrow\quad \Delta S_{univers} = 0$$

### Transformation irréversible monotherme

$$\Delta S_{syst} = \frac{Q_{rév}}{T}, \quad \Delta S_{ext} = -\frac{Q_{irrév}}{T}$$

Or $Q_{rév} > Q_{irrév}$ (car $W_{rév} < W_{irrév}$), donc $\Delta S_{univers} > 0$.

## Création irréversible d'entropie

L'entropie d'un système varie pour deux raisons :

$$dS_{syst} = \delta_eS + \delta_iS$$

- $\delta_eS = \dfrac{\delta Q}{T} = -dS_{ext}$ : **échange** d'entropie avec l'extérieur, lié à l'échange de chaleur ; de signe quelconque.
- $\delta_iS$ : **création** d'entropie à l'intérieur du système ; jamais négative.

En sommant avec $dS_{ext} = -\delta_eS$ :

$$\boxed{dS_{univers} = \delta_iS \ge 0}$$

C'est le **critère fondamental** de spontanéité ou de réversibilité :

- toute transformation spontanée crée de l'entropie dans le système ;
- une transformation réversible ne crée jamais d'entropie ($\delta_iS = 0$).

### Origine physique de $\delta_iS$

Des variations locales de $T$, $P$ ou de composition provoquent des transferts internes de chaleur ou de matière :

- irréversibilité **thermique** (transfert de chaleur sous un écart de température fini) ;
- **diffusion** (mélange) ;
- irréversibilité **mécanique** (détente brutale contre $P_{ext} \ne P$) ;
- **frottements** ;
- réaction chimique hors équilibre.

## Lien avec la suite

Au [[Chapitre 4 - Enthalpie libre et équilibre chimique|chapitre 4]], le terme $T\delta_iS$ réapparaît dans l'équation fondamentale $dU = TdS - T\delta_iS + \delta W_{utile} - P_{ext}dV$, et l'enthalpie libre permet d'exprimer ce critère sans regarder l'extérieur.
