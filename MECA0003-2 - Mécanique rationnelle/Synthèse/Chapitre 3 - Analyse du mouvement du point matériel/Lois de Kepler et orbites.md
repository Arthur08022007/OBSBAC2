# Lois de Kepler et orbites

> **Chapitre 3** · Livre § 3.9.3 et 3.9.4 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=68|syllabus p. 68]] · [[Chapitre 3 - Analyse du mouvement du point matériel|retour au chapitre]]

Applications de la [[Force centrale]] en $1/r^2$, avec $\mu = GM$.

## Lois de Kepler

1. **Loi des orbites** : les planètes décrivent des ellipses dont le Soleil occupe un foyer.
2. **Loi des aires** : le rayon vecteur Soleil-planète balaie des aires égales en des temps égaux. La vitesse aréolaire est $\dfrac{d\Sigma}{dt} = \dfrac{\vert h\vert}{2}$ : c'est la conservation du moment cinétique.
3. **Loi des périodes** : les carrés des périodes sont proportionnels aux cubes des demi-grands axes :

$$\frac{T^2}{a^3} = \frac{4\pi^2}{\mu}$$

## Vitesse d'échappement

Vitesse minimale pour échapper à l'attraction terrestre (énergie totale nulle) :

$$v_e = \sqrt{\frac{2GM}{R}}\approx 11{,}2\ \text{km/s}$$

## Orbite circulaire

$$v_O = \sqrt{\frac{GM}{R_O}}$$

La vitesse dépend de l'altitude $R_O - R$.

## Orbite géostationnaire

Orbite **équatoriale** sur laquelle la vitesse angulaire du satellite est égale à celle de la rotation de la Terre sur elle-même. Le satellite reste à l'aplomb du même point : c'est l'orbite des satellites de communication. Par la 3e loi de Kepler :

$$R_{GEO} = \sqrt[3]{\frac{GMT^2}{4\pi^2}}$$

où $T$ est un **jour sidéral** et $G$ la constante de Cavendish. Altitude d'environ **35 800 km**.

## Orbite de transfert de Hohmann

Pour passer d'une orbite circulaire à une autre, coplanaire, avec peu d'énergie, on suit une demi-ellipse tangente aux deux cercles : périgée sur le petit cercle, apogée sur le grand. Deux poussées tangentielles suffisent.

Exemple : pour aller en orbite géostationnaire, on part d'une orbite basse (LEO) puis on suit une orbite de Hohmann. Une poussée dans le sens du mouvement augmente le moment cinétique $H = mr^2\dot\theta$.

Complément (hors synthèses) : avec $a_t = (r_1 + r_2)/2$ et la relation $v^2 = \mu\left(\frac2r - \frac1{a}\right)$, les deux impulsions valent $\Delta v_1 = \sqrt{\mu/r_1}\left(\sqrt{2r_2/(r_1+r_2)} - 1\right)$ et $\Delta v_2 = \sqrt{\mu/r_2}\left(1 - \sqrt{2r_1/(r_1+r_2)}\right)$.

## À l'examen

Orbite géostationnaire et orbite de Hohmann sont des questions de théorie (voir [[Questions de théorie]]).
