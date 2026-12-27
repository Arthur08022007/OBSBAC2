# Quanta et dualité onde-particule

Retour à [[PHYS2022-2 - Physique 3 Ondes et quanta]] · précédent : [[Relativité]] · suivant : [[Questions d'examen - Physique 3]]

> [!info] Poids à l'examen
> Pas de question entière, mais des sous-questions de 5 points : photon et Einstein (**sept. 2025**), interférences d'électrons (**janv. 2026**).

Fil du chapitre : trois expériences que les ondes classiques n'expliquent pas, puis l'idée inverse, la matière qui se comporte comme une onde.

## 1. Le corps noir

![[phys3-corps-noir.svg|760]]

$$P=\sigma AeT^4\ (\text{Stefan},\ \sigma=5{,}670\cdot10^{-8}),\qquad\lambda_{max}T=2{,}898\cdot10^{-3}\ \mathrm{m\cdot K}\ (\text{Wien})$$

La théorie classique (Rayleigh-Jeans), $I=2\pi ck_BT/\lambda^4$, convient aux grands $\lambda$ mais **diverge** aux petits : c'est la **catastrophe ultraviolette**.

**Planck (1900)** suppose que les oscillateurs n'ont que des énergies $E_n=nh\nu$ :

$$I(\lambda,T)=\frac{2\pi hc^2}{\lambda^5\left(e^{hc/\lambda k_BT}-1\right)}$$

Aux petits $\lambda$, un quantum coûte bien plus que $k_BT$ : ces modes ne sont pas excités et la divergence disparaît. Aux grands $\lambda$, $e^x-1\approx x$ redonne Rayleigh-Jeans.

## 2. L'effet photoélectrique

![[phys3-photoelectrique-montage.svg|720]]

**Montage** : on éclaire E et on mesure le courant $i$ en fonction de la tension $V$. En inversant la tension jusqu'à annuler $i$, on lit $V_0$, donc $K_{max}=eV_0$. Résultats :

![[phys3-photoelectrique.svg|720]]

| Observation | Attente classique | Photon |
| --- | --- | --- |
| fréquence **seuil** $\nu_0$ | toute fréquence convient si l'intensité suffit | il faut $h\nu\geq\varphi$ |
| $K_{max}$ indépendant de l'intensité | devrait augmenter | plus de photons, pas plus énergétiques |
| $K_{max}$ croît avec $\nu$ | pas de lien | $E=h\nu$ |
| émission **immédiate** | délai d'accumulation | un photon, un électron |

$$\boxed{h\nu=K_{max}+\varphi},\qquad\varphi=h\nu_0,\qquad K_{max}=eV_0$$

$\varphi$ est ici le **travail d'extraction**, propre au métal. Interprétation d'**Einstein** (1905). Applications : photomultiplicateur, imagerie PET.

![[phys3-photomultiplicateur.svg|740]]

**Photomultiplicateur** : l'effet photoélectrique donne le premier électron, les dynodes l'amplifient. En PET, des anneaux de ces tubes détectent les photons gamma, convertis en lumière par un cristal scintillant.

## 3. L'atome de Bohr (1913)

Les gaz émettent des **raies**, pas un spectre continu. Bohr ne garde que certaines orbites. Dans la lecture ondulatoire, l'onde de l'électron doit se refermer sur elle-même, comme une onde stationnaire :

$$2\pi r_n=n\lambda=\frac{nh}{m_ev}$$

Avec l'attraction coulombienne $\dfrac{e^2}{4\pi\varepsilon_0r^2}=\dfrac{m_ev^2}r$ :

$$r_n=\frac{n^2h^2\varepsilon_0}{\pi m_ee^2}=n^2a_0,\quad a_0=5{,}292\cdot10^{-11}\ \mathrm m,\qquad\boxed{E_n=-\frac{13{,}6}{n^2}\ \mathrm{eV}}$$

![[phys3-bohr-niveaux.svg|760]]

Un photon porte la différence entre deux niveaux : $h\nu=E_i-E_f$. **Exemple** : de $n=3$ ($-1{,}51$) à $n=2$ ($-3{,}39$), $1{,}88$ eV, soit $\lambda\approx1240/1{,}88\approx660$ nm (656 nm sans arrondis) : raie rouge.

## 4. Les ondes de matière

De Broglie (1923) étend au cas massif la relation du photon :

$$\boxed{\lambda=\frac hp}=\frac h{\sqrt{2mE}}\quad(\text{non relativiste, }E\text{ cinétique})$$

| Objet | $\lambda$ calculée |
| --- | --- |
| électron, 144 eV | $1{,}0\cdot10^{-10}$ m (taille d'un atome) |
| neutron thermique, 25 meV | $1{,}8\cdot10^{-10}$ m |
| particule α, 40 MeV | $2{,}3\cdot10^{-15}$ m |
| éléphant de 5 t à 40 km/h | $1{,}2\cdot10^{-38}$ m |

> [!warning] Deux valeurs de la slide à vérifier
> La [[PHYS2022-2_Nguyen_2627_07.pdf#page=29|slide 7-29]] donne $2\cdot10^{-13}$ m pour la particule α et $10^{-29}$ m pour l'éléphant. Avec $\lambda=h/p$, je trouve les valeurs du tableau (masse de 5 t supposée pour l'éléphant). La conclusion ne change pas : à notre échelle, $\lambda$ est inobservable. À demander au cours si tu dois citer ces chiffres.

**Preuve** : Davisson et Germer (1927) observent la diffraction d'électrons par un cristal. **Application** : le microscope électronique, dont la résolution dépasse celle de l'optique car $\lambda$ y est bien plus courte.

![[phys3-davisson-germer.svg|720]]

*(Les valeurs numériques, 54 V et 50°, sont historiques et ne viennent pas des slides.)*

![[phys3-electrons-fentes.svg|760]]

**Fentes de Young avec des électrons** : les impacts isolés semblent aléatoires, les franges n'apparaissent qu'en les accumulant.

## Onde ou particule ?

> [!tip] À retenir
> La lumière et la matière **se propagent comme des ondes et interagissent comme des particules**. L'onde donne la probabilité de détection ; la détection est ponctuelle.

| Comportement ondulatoire | Comportement corpusculaire |
| --- | --- |
| Young, diffraction, polarisation, Davisson-Germer | corps noir, photoélectrique, raies, pression de radiation |

## Où relire

- ondes ou particules : [[PHYS2022-2_Nguyen_2627_07.pdf#page=16|slide 7-16]] ; corps noir : [[PHYS2022-2_Nguyen_2627_07.pdf#page=17|slide 7-17]] à [[PHYS2022-2_Nguyen_2627_07.pdf#page=20|slide 7-20]] ; photoélectrique : [[PHYS2022-2_Nguyen_2627_07.pdf#page=22|slide 7-22]] à [[PHYS2022-2_Nguyen_2627_07.pdf#page=24|slide 7-24]] ; PMT et PET : [[PHYS2022-2_Nguyen_2627_07.pdf#page=25|slide 7-25]], [[PHYS2022-2_Nguyen_2627_07.pdf#page=26|slide 7-26]]
- raies et Bohr : [[PHYS2022-2_Nguyen_2627_07.pdf#page=27|slide 7-27]], [[PHYS2022-2_Nguyen_2627_07.pdf#page=28|slide 7-28]] ; de Broglie : [[PHYS2022-2_Nguyen_2627_07.pdf#page=29|slide 7-29]] ; électrons : [[PHYS2022-2_Nguyen_2627_07.pdf#page=31|slide 7-31]], [[PHYS2022-2_Nguyen_2627_07.pdf#page=32|slide 7-32]] ; microscopes : [[PHYS2022-2_Nguyen_2627_07.pdf#page=33|slide 7-33]] à [[PHYS2022-2_Nguyen_2627_07.pdf#page=35|slide 7-35]]
