# Algo - Choc et centre de percussion

Question type : « à quelle hauteur frapper pour que le mouvement initial soit un roulement sans glissement quels que soient $\mu$ et $F$ » ou « sans réaction à l'appui ». Sorti en janvier 2024 (cheval à bascule). Cours : [[Pendule plan et centre de percussion]].

## Algorithme

1. **Instant initial** : le solide est au repos, donc $\dot\theta = 0$, $\theta = 0$ ; seules les **accélérations** comptent. Tous les termes en $\dot\theta^2$ disparaissent.
2. **Forces** : poids, réaction $N\,\mathbf E_y + T\,\mathbf E_x$ au contact ou à l'appui, force de choc $\mathbf F$ (très grande, très brève) à la hauteur $h$.
3. **Th. I** à l'instant initial, projeté : $m\ddot x_C = T + F$ et $N = mg$ (le choc est horizontal).
4. **Th. II en $C$** : $J_C\ddot\theta = (\text{bras de }T)\,T - (\text{bras de }F)\,F$.
5. **Liaison** : RSG pour relier $\ddot x_C$ et $\ddot\theta$, ou point fixe pour un pendule.
6. **Éliminer $\ddot\theta$** et exprimer $T$ (ou la réaction à l'appui) en fonction de $F$ :
   $$T = -\frac{J_C - m\,\ell\,R}{J_C + mR^2}\,F$$
   avec $R$ la distance verticale du contact à $C$ et $\ell$ la hauteur de la force au-dessus de $C$.
7. **Condition « quels que soient $\mu$ et $F$ »** : $F$ peut être arbitrairement grand, donc $\vert T\vert\le\mu N$ ne tient toujours que si **$T = 0$**. D'où $\ell = J_C/(mR)$.
8. **Hauteur au-dessus du contact** : $h = R + \dfrac{J_C}{mR}$. C'est le **centre de percussion**.

## Exemple : cheval à bascule (janvier 2024)

Arc de rayon $a$, centre $O'$, $C$ à la distance $d$ sous $O'$, donc $R = a - d$. Moment de $\mathbf F$ donné : $F[d(1 - \cos\theta) - \ell]$, avec $\ell = h + d - a$.

- À $t = 0$ : $m(d - a)\ddot\theta = T + F$ et $J_C\ddot\theta = (a - d)T - F\ell$.
- $T = -\dfrac{J_C - m\ell(a - d)}{J_C + m(a - d)^2}F$.
- $T = 0$ si $\ell = \dfrac{J_C}{m(a - d)}$, c'est-à-dire $h = a - d + \dfrac{J_C}{m(a - d)}$.

## Cas connus

- Boule de billard de rayon $a$ : $h = \frac25a$ au-dessus du centre.
- Pendule composé suspendu en $O$ à la distance $a$ de $C$ : percussion à $a + J_C/(ma)$ de l'axe, la réaction de l'axe ne varie pas.

## Pièges

- La force de choc est arbitrairement grande : seule l'annulation exacte de $T$ fonctionne pour tout $F$.
- Écrire le théorème II **en $C$**, pas au point de contact qui est mobile.
