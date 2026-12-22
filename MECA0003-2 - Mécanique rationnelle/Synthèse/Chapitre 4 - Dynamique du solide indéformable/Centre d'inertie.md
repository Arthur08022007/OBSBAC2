# Centre d'inertie

> **Chapitre 4** · Livre § 4.3 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=113|syllabus p. 113]] · [[Chapitre 4 - Dynamique du solide indéformable|retour au chapitre]]

## Définition

Point $C$ tel que le moment statique soit celui de toute la masse placée en $C$ :

$$m\,\mathbf c = \mathbf Q_O = \int_{\text{solide}}\mathbf s\;dm$$

Il se déplace comme un point matériel de masse $m$ soumis à la résultante des forces extérieures (voir [[Théorème I - quantité de mouvement]]). Pour un corps homogène, $m = \rho V$.

## Symétries

Le centre d'inertie appartient à tous les **éléments de symétrie matérielle** du solide. Un axe de symétrie contient $C$ et est aussi un axe principal d'inertie (voir [[Tenseur d'inertie]]). Deux axes de symétrie suffisent souvent à trouver $C$ sans calcul.

## Principe de superposition

La définition est linéaire. Si le système est formé de deux parties :

$$m = m_1 + m_2, \qquad m\,\mathbf c = m_1\mathbf c_1 + m_2\mathbf c_2$$

Pour un **trou** (disque percé, encoche), on soustrait : $m\,\mathbf c = m_1\mathbf c_1 - m_2\mathbf c_2$, avec $m = m_1 - m_2$.

## Théorèmes de Guldin

**1er théorème (courbe).** Arc plan homogène de longueur $L$, qui engendre en tournant autour d'un axe $Oz$ de son plan (qu'il ne traverse pas) une surface d'aire $\Sigma$. La distance de son centre d'inertie à l'axe vaut :

$$r_c = \frac{\Sigma}{2\pi L}$$

**2e théorème (surface).** Surface plane homogène d'aire $\Sigma$, qui engendre un volume $V$ en tournant autour d'un axe de son plan qui ne la traverse pas :

$$r_c = \frac{V}{2\pi\Sigma}$$

On s'en sert dans les deux sens : connaître $r_c$ par symétrie donne l'aire ou le volume, et inversement.

## Formulaire

| Objet homogène | Position de $C$ |
| --- | --- |
| Arc de cercle, rayon $R$, angle au centre $2\alpha$ | $x_c = R\,\dfrac{\sin\alpha}{\alpha}$ depuis le centre |
| Demi-cercle (arc) | $x_c = \dfrac{2R}{\pi}$ |
| Secteur circulaire, angle $2\alpha$ | $x_c = \dfrac23 R\,\dfrac{\sin\alpha}{\alpha}$ |
| Demi-disque | $x_c = \dfrac{4R}{3\pi}$ |
| Demi-boule | $z_c = \dfrac38 R$ depuis la base |
| Cône plein, hauteur $h$ | $z_c = \dfrac34 h$ depuis le sommet |

Rappels d'aires et volumes : calotte sphérique d'aire $2\pi Rh$ et de volume $\frac{\pi}{3}h^2(3R - h)$ ; sphère $4\pi R^2$ et $\frac43\pi R^3$ ; cône $\frac13\pi R^2 h$, surface latérale $\pi R l$.

## Calcul direct

Ne pas hésiter à intégrer : $\int dm = \rho\iiint dx\,dy\,dz$. Les coordonnées cylindriques (jacobien $r$) sont souvent les plus simples, même pour une sphère. Voir [[Méthode - solide]].
