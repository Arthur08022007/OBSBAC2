# Propriétés colligatives

Les **propriétés colligatives** sont des propriétés des solutions **diluées** qui ne dépendent que du **nombre** de particules de soluté, pas de leur nature :

- abaissement de la tension de vapeur ;
- élévation du point d'ébullition (ébullioscopie) ;
- abaissement du point de fusion (cryoscopie) ;
- osmose.

Hypothèses : le soluté B n'est **pas volatil** (absent de la vapeur) et ne se dissout **pas** dans le solvant solide. On note A le solvant.

## Origine commune

Dans la solution, $\mu_{A,\ell} = \mu^\circ_{A,\ell} + RT\ln x_A$ avec $x_A < 1$ : le soluté **abaisse le potentiel chimique** du solvant liquide, alors que ceux de la vapeur et du solide (purs) ne changent pas. Le liquide est donc stabilisé sur un domaine de $T$ plus large.

## Abaissement de la tension de vapeur

Solvant pur à l'équilibre : $\mu^\circ_{A,\ell} = \mu^\circ_{A,g} + RT\ln P_A^*$. Avec soluté : $\mu^\circ_{A,\ell} + RT\ln x_A = \mu^\circ_{A,g} + RT\ln P_A$. En soustrayant :

$$P_A = x_A\,P_A^* < P_A^* \qquad \frac{P_A^* - P_A}{P_A^*} = x_B$$

C'est la loi de Raoult appliquée au solvant. Sous $P_{ext} = 1$ atm, l'eau salée a une tension de vapeur plus faible que l'eau pure.

## Ébullioscopie et cryoscopie

Comme $P_A < P_A^*$, il faut chauffer plus pour atteindre $P_{ext}$ : la température d'ébullition **augmente**. Comme $\mu_{A,\ell}$ baisse et que le solide pur n'est pas affecté, la température de fusion **diminue** (sel sur les routes). Pour une solution diluée, en développant $\ln x_A \approx -x_B$ dans l'égalité des potentiels chimiques (même démarche que van't Hoff) :

$$\Delta T_{éb} = \frac{RT_{éb}^{*2}}{\Delta_{vap}H}\,x_B \qquad \Delta T_{fus} = -\frac{RT_{fus}^{*2}}{\Delta_{fus}H}\,x_B$$

souvent écrites $\Delta T = K\,m_B$ avec la molalité $m_B$ et les constantes ébullioscopique et cryoscopique du solvant. *(Formes quantitatives classiques, que les slides ne détaillent pas.)*

## Osmose

Une membrane **semi-perméable** laisse passer le solvant mais pas le soluté. Le solvant pur ($\mu^\circ_A$) a un potentiel plus élevé que dans la solution ($\mu^\circ_A + RT\ln x_A$) : il traverse vers la solution. L'équilibre est atteint quand la solution est sous une surpression $\Pi$, la **pression osmotique**, qui remonte son potentiel chimique ($(\partial\mu/\partial P)_T = V_m > 0$) :

$$\mu_A^\circ(T,P) = \mu_A^\circ(T,P+\Pi) + RT\ln x_A \quad\Rightarrow\quad \Pi\,V_{m,A} = -RT\ln x_A \approx RT\,x_B$$

d'où la loi de van 't Hoff $\Pi = c_B\,RT$ pour une solution diluée. Exemple : les globules rouges gonflent et éclatent dans l'eau pure (milieu hypotonique) et se ratatinent dans une solution trop concentrée (hypertonique).

## Pièges

- Compter les **particules** : un sel qui se dissocie (NaCl → Na⁺ + Cl⁻) compte double.
- Ces lois ne valent que pour des solutions diluées et idéales.
