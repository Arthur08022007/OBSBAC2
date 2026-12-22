# Pendule plan et centre de percussion

> **Chapitre 5** · Livre § 5.2, p. 230 · Slides [[Slides_8_2020.pdf#page=5|8 (2020), p. 5-10]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=136|syllabus p. 136]] · [[Chapitre 5 - Solides en mouvement plan|retour au chapitre]]

## Pendule plan

Solide de masse $m$ mobile autour d'un axe horizontal fixe passant par $O$, avec $\Vert\overrightarrow{OC}\Vert = a$. $\mathbf e_r$ va de $O$ vers $C$, et $\theta$ se mesure depuis la verticale descendante : $\mathbf c = a\,\mathbf e_r$, $\boldsymbol\omega = \dot\theta\,\mathbf e_z$, $\dot{\mathbf c} = a\dot\theta\,\mathbf e_\theta$.

- **ddl** : $3 - 2$ ($O$ fixe) $= 1$. Coordonnée généralisée $\theta$.
- **Forces** : $m\mathbf g$ en $C$, réaction $\mathbf R$ en $O$.

Quatre chemins mènent au même résultat :

| Théorème | Équation | Remarque |
| --- | --- | --- |
| III en $O$ | $\dot T_O = m\mathbf g\cdot\dot{\mathbf c}$ | le plus direct : intégrale première |
| II en $O$ | $\dot{\mathbf H}_O = a\,\mathbf e_r\wedge m\mathbf g$ | $\mathbf R$ n'intervient pas |
| II en $C$ | $\dot{\mathbf H}_C = -a\,\mathbf e_r\wedge\mathbf R$ | il faut aussi le théorème I |
| I | $m\ddot{\mathbf c} = m\mathbf g + \mathbf R$ | donne $\mathbf R$ une fois $\theta$ connu |

$$\frac12(ma^2 + J_C)\,\dot\theta^2 - mga\cos\theta = E \qquad\Leftrightarrow\qquad (ma^2 + J_C)\,\ddot\theta + mga\sin\theta = 0$$

où $ma^2 + J_C = J_O$ par le théorème de transport (voir [[Tenseur d'inertie]]).

## Pendule simple équivalent

Un [[Pendule simple et pendule tournant|pendule simple]] de longueur $\ell$ vérifie $\ddot\theta + \frac g\ell\sin\theta = 0$. Par comparaison :

$$\omega = \sqrt{\frac{mga}{ma^2 + J_C}}, \qquad \ell_{eq} = \frac{ma^2 + J_C}{ma} = a + \frac{J_C}{ma} > a$$

## Centre d'oscillation

C'est le point $P$ de la droite $OC$ situé à la distance $\ell_{eq}$ de $O$. Si on suspend le pendule en $P$, $a$ devient $a' = \ell_{eq} - a = \dfrac{J_C}{ma}$, et

$$\ell'_{eq} = a' + \frac{J_C}{ma'} = \frac{J_C}{ma} + a = \ell_{eq}$$

La pulsation est donc **la même** : $O$ et $P$ sont réciproques.

## Centre de percussion

> [!important] Définition (question de théorie)
> Le **centre de percussion** est le point où l'on peut appliquer des forces arbitrairement grandes, comme les forces impulsionnelles d'un choc, **sans provoquer de réaction aux appuis**.

Pour le pendule plan, c'est le centre d'oscillation $P$ : la réaction en $O$ est indépendante de la force $\mathbf F$ appliquée en $P$ perpendiculairement à $OC$. Exemples : raquette de tennis, club de golf.

### Boule frappée sans la faire glisser

Boule de rayon $a$, frappée horizontalement par $F(t)$ à la hauteur $h$ au-dessus de $C$, $\mathbf R = N\mathbf e_y + T\mathbf e_x$ :

$$m\ddot x = F + T, \qquad 0 = N - mg, \qquad J_C\,\ddot\theta = aT - Fh, \qquad \dot x + a\dot\theta = 0 \text{ (RSG)}$$

En éliminant $\ddot x$ et $\ddot\theta$ :

$$T = -\frac{J_C - mah}{J_C + ma^2}\,F$$

Le RSG exige $\vert T\vert\le\mu_s mg$. C'est vrai **pour tout $F$** seulement si $T = 0$ :

$$h = \frac{J_C}{ma} \qquad\text{et, pour une sphère } \left(J_C = \tfrac25 ma^2\right) : \quad h = \frac25 a$$

Voir [[Questions de théorie]] et [[Algo - Choc et centre de percussion]].
