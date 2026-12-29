# Procédure de résolution - Mécanique des matériaux

Retour à [[MECA0001-2 - Mécanique des matériaux]]

Mode d'emploi : partir du **graphe maître**, qui renvoie vers une fiche (A à J). Chaque fiche contient un graphe à suivre dans l'ordre, les formules utiles et les pièges. Les résultats des anciennes questions sont [[#Anciennes questions d'examen|en fin de note]], pour s'entraîner et se contrôler.

> [!info] Ce que couvre cette note
> Toutes les questions d'examen présentes dans le dossier du cours (2005 à 2013, plus les questions de théorie de la synthèse 2019) et les 15 séances de TP. Aucun examen complet récent n'est dans le dossier : la forme actuelle de l'examen est donc à vérifier sur eCampus.

## Graphe maître

```mermaid
flowchart LR
    Q["Que demande l'énoncé ?"]
    Q --> S["Réactions, efforts internes,<br/>diagrammes"]
    Q --> C["Contraintes, résistance,<br/>dimensionnement"]
    Q --> D["Déplacement<br/>ou rotation"]
    Q --> I["Stabilité"]

    S -->|"poutres, portique, rotule"| A["FICHE A<br/>Réactions et MNT"]
    S -->|"barres chargées aux nœuds"| B["FICHE B<br/>Treillis"]

    C -->|"dans une section de poutre"| CC["FICHE C<br/>Contraintes et von Mises"]
    C -->|"section à deux matériaux"| E["FICHE E<br/>Deux matériaux"]
    C -->|"état (σ, τ) déjà connu"| F["FICHE F<br/>Mohr"]
    C -->|"bloc, encoche, chaudière"| G["FICHE G<br/>Hooke"]

    D -->|"flexion, torsion"| H["FICHE H<br/>Flèches"]
    D -->|"allongement"| G

    I -->|"barre comprimée"| J["FICHE I<br/>Flambement, 2e ordre"]
    I -->|"objet posé, sans traction"| K["FICHE J<br/>Basculement, noyau central"]

    classDef q fill:#fde68a,stroke:#b45309,color:#111
    classDef f fill:#bfdbfe,stroke:#1d4ed8,color:#111
    class Q q
    class A,B,CC,E,F,G,H,J,K f
```

La fiche D (caractéristiques de la section) n'est presque jamais demandée seule : elle sert aux fiches C, E, H et I. Question de théorie : [[Questions de théorie - Mécanique des matériaux]].

**Une question enchaîne souvent plusieurs fiches :**

| Énoncé type | Chemin |
| --- | --- |
| « Réactions puis diagrammes » | A |
| « Von Mises aux points 1, 2, 3 de l'encastrement » | A (réduction) → D → C |
| « Trouver $h$, $L$ ou $P$ maximum » | A → D → C ou E, avec l'inconnue laissée en lettre |
| « Calculer $M$ pour que $v_A = 0$ » | A → H |
| « Flambement, flèche totale, contraintes max et min » | I → H → I → C |

## Fiche A - Réactions et diagrammes MNT

```mermaid
flowchart TD
    A1["Schéma rendu libre :<br/>appuis remplacés par leurs réactions"] --> A2{"Combien de<br/>réactions ?"}
    A2 -->|"3"| A3["3 équilibres<br/>sur la structure entière"]
    A2 -->|"4 avec 1 rotule"| A4["Couper à la rotule (M = 0) :<br/>2 corps, 6 équations"]
    A4 --> A5["Commencer par le corps<br/>qui a 3 inconnues"]
    A3 --> A6
    A5 --> A6["Découper en plages : nœud, charge,<br/>appui, changement d'inclinaison"]
    A6 --> A7["Par plage : couper, garder le côté<br/>le plus simple, écrire N(x), T(x), M(x)"]
    A7 --> A8["Valeurs aux extrémités<br/>et M extrémal là où T = 0"]
    A8 --> A9{"Contrôles :<br/>dM/dx = T,<br/>équilibre des nœuds ?"}
    A9 -->|"non"| A7
    A9 -->|"oui"| A10["Tracer : signes, valeurs,<br/>unités, fourches"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    class A10 ok
```

**Raccourcis**

- Une **barre bi-articulée non chargée** ne reprend que $N$, dirigé selon son axe : une seule inconnue au lieu de deux.
- Prendre les moments autour du point où passent le plus d'inconnues.
- Plage inclinée d'un angle $\alpha$ : projeter les forces **sur l'axe de la poutre** ($N$) et perpendiculairement ($T$).
- Charge triangulaire : résultante $p_{max}L/2$, à $L/3$ du côté de $p_{max}$.
- Cas de base : $PL/4$, $pL^2/8$, $PL$ et $pL^2/2$ (console).

**Pièges**

- Dans $M(x)$, utiliser la charge répartie **de la partie coupée**, pas la résultante totale.
- Une force appliquée exactement à la rotule se place sur **un seul** des deux corps.
- Un résultat négatif indique un sens opposé au sens choisi. Garder le signe dans la suite.

Cours : [[Statique et réactions d'appui]], [[Diagrammes MNT]]

## Fiche B - Treillis

```mermaid
flowchart TD
    B1["Compter nœuds n, barres b, réactions r"] --> B2{"2n = b + r<br/>et triangulé ?"}
    B2 -->|"non"| B3["Pas résoluble avec<br/>les méthodes du cours"]
    B2 -->|"oui"| B4{"Réactions calculables<br/>directement ?"}
    B4 -->|"r = 3"| B5["3 équilibres globaux"]
    B4 -->|"r = 4 et rotule<br/>entre deux corps"| B6["Couper à la rotule"]
    B4 -->|"non"| B7["Les trouver avec les barres,<br/>en partant d'un nœud à 2 inconnues"]
    B5 --> B8
    B6 --> B8
    B7 --> B8["Retirer les barres à effort nul"]
    B8 --> B9{"Combien de barres<br/>demandées ?"}
    B9 -->|"quelques-unes"| B10["RITTER : couper 3 barres,<br/>moments au point de concours<br/>des 2 barres non cherchées"]
    B9 -->|"toutes"| B11["NŒUD À NŒUD :<br/>2 inconnues à la fois"]
    B10 --> B12["Tableau N : + traction, − compression"]
    B11 --> B12

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    classDef ko fill:#fecaca,stroke:#b91c1c,color:#111
    class B12 ok
    class B3 ko
```

**Barres à effort nul**, à un nœud **non chargé** (et sans appui) :

- 2 barres non alignées : les deux sont nulles ;
- 3 barres dont 2 alignées : la troisième est nulle, les deux alignées sont égales.

Recommencer après chaque barre retirée : une barre nulle peut en révéler une autre.

**Piège** : dessiner tous les $N$ inconnus en traction (ils **sortent** du nœud), sinon les signes se mélangent. Si une barre comprimée est longue, vérifier aussi son flambement (fiche I, $K = 1$).

Cours : [[Treillis]]

## Fiche C - Contraintes dans une section et von Mises

C'est l'enchaînement le plus long du cours.

```mermaid
flowchart TD
    C1["Réduire toutes les charges à la section"] --> C2["Flexion : bras de levier au CG"]
    C1 --> C3["Torsion : bras de levier au CT"]
    C2 --> C4["Liste des 6 efforts :<br/>N, Ty, Tz, My, Mz, Mt"]
    C3 --> C4
    C4 --> C5["Fiche D : A, Iy, Iz, It, Sn"]
    C5 --> C6["CONTRAINTES σ"]
    C5 --> C7["CONTRAINTES τ"]
    C6 --> C8["N : σ = N / A"]
    C6 --> C9["My et Mz dans les API :<br/>σ = M × distance / I"]
    C7 --> C10["T : τ = T Sn / (e I)"]
    C7 --> C11["Mt : formule selon<br/>le type de section"]
    C8 --> C12["Tableau : une ligne par point,<br/>signes compris"]
    C9 --> C12
    C10 --> C12
    C11 --> C12
    C12 --> C13["σVM = √(σ² + 3τ²)"]
    C13 --> C14{"σVM ≤ Re / s ?"}
    C14 -->|"oui"| C15["La section résiste"]
    C14 -->|"non"| C16["Elle ne résiste pas :<br/>redimensionner"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    classDef ko fill:#fecaca,stroke:#b91c1c,color:#111
    class C15 ok
    class C16 ko
```

### C.1 Réduire les charges à la section

Pour chaque force, de composantes connues, appliquée à $(d_x, d_y, d_z)$ de la section ($x$ selon l'axe de la poutre) :

| Composante | Effort direct | Moments créés |
| --- | --- | --- |
| $F_x$ (axiale) | $N$ | $M_y$ si excentrée selon $z$, $M_z$ si excentrée selon $y$ |
| $F_y$ | $T_y$ | $M_z = F_y\,d_x$ ; torsion $F_y \times$ (écart au CT selon $z$) |
| $F_z$ | $T_z$ | $M_y = F_z\,d_x$ ; torsion $F_z \times$ (écart au CT selon $y$) |

Une force **parallèle** à un axe, ou qui le **coupe**, ne crée pas de moment autour de cet axe.

### C.2 Signe des σ

Ne pas se fier à la formule : dessiner la **déformée**. La fibre qui s'allonge est tendue ($\sigma > 0$), celle qui se raccourcit est comprimée. Un point situé sur l'axe neutre d'un moment a $\sigma = 0$ pour ce moment.

### C.3 Choisir la formule de torsion

```mermaid
flowchart TD
    T1{"Forme de la section ?"}
    T1 -->|"circulaire, pleine<br/>ou creuse"| T2["τ = Mt ρ / Ip"]
    T1 -->|"rectangle massif"| T3["τ = Mt / (α h b²)<br/>milieu des grands côtés"]
    T1 -->|"parois minces"| T4{"Contour fermé ?"}
    T4 -->|"oui, tube"| T5["BREDT : τ = Mt / (2 S e)<br/>S : aire dans la ligne moyenne"]
    T4 -->|"non : U, I, T, L,<br/>tube fendu"| T6["τ = Mt e / It<br/>It = k Σ h b³ / 3<br/>e : épaisseur au point"]

    classDef f fill:#bfdbfe,stroke:#1d4ed8,color:#111
    class T2,T3,T5,T6 f
```

$k = 1$ (cornière, tube fendu) ; $1{,}1$ (U, T) ; $1{,}25$ (I, H). Coefficients $\alpha$ : [[Torsion]]. En section ouverte, $\tau = 0$ aux extrémités des parois et à mi-épaisseur.

### C.4 Cisaillement : calculer $S_n$

1. $I$ est l'inertie autour de l'axe **perpendiculaire** à $T$.
2. Partir d'un endroit où $\tau = 0$ : un **bout libre**, ou l'**axe de symétrie** parallèle à $T$ pour un tube.
3. Avancer le long de la paroi jusqu'au point : $S_n = \sum$ aire × distance de son CG à l'axe neutre.
4. $e$ est l'épaisseur **au point étudié**.

### C.5 Où est le centre de torsion ?

| Section | CT |
| --- | --- |
| Deux axes de symétrie (I, H, tube rectangulaire) | au CG |
| Parois concourantes (L, T) | au point de concours |
| U | sur l'axe de symétrie, hors du U, à $t = \dfrac{e\,h^2b^2}{4I}$ de l'âme |

### C.6 Combiner et présenter

| Point | $\sigma_N$ | $\sigma_{M_y}$ | $\sigma_{M_z}$ | $\sigma_{tot}$ | $\tau_{T}$ | $\tau_{M_t}$ | $\tau_{tot}$ | $\sigma_{VM}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | | | | | | | | |
| 2 | | | | | | | | |
| 3 | | | | | | | | |

- Mettre une **flèche** à côté de chaque $\tau$ : même sens, on additionne ; sens opposés, on soustrait. En section ouverte, la torsion change de sens d'une face à l'autre de la paroi : la face la plus sollicitée est celle où les deux s'ajoutent.
- **Dessin des flux** : pour $T$, le flux descend dans l'âme dans le sens de $T$ ; pour $M_t$, il **tourne** dans le sens du moment (une boucle dans un tube, un aller-retour dans l'épaisseur d'une section ouverte).
- Matériau **fragile** : comparer plutôt $\sigma_1$ à $R_r$ ([[Critères de résistance]]).

**Dimensionnement en flexion** : $W_{nec} = \dfrac{M_{max}\,s}{R}$. Si les résistances en traction et en compression diffèrent, faire **les deux** vérifications et garder la plus sévère.

**Poutre collée ou clouée** : effort rasant par unité de longueur $\dfrac{dR}{dx} = \dfrac{TS_n}{I}$, avec $S_n$ de la partie au-delà du joint. Espacement des clous : $a \le \dfrac{R_{clous}\,I}{T\,S_n}$.

**Pièges**

- Le catalogue des profilés nomme souvent $y$ l'axe fort, l'énoncé parfois autrement. Repérer l'axe fort sur le **dessin**.
- Si $M$ n'est pas selon un API, le **décomposer** avant d'utiliser Navier.

Cours : [[Sollicitations composées]], [[Flexion]], [[Torsion]], [[Cisaillement et centre de torsion]]

## Fiche D - Caractéristiques d'une section

```mermaid
flowchart TD
    D1["Découper en rectangles, disques, profilés<br/>(un trou compte en négatif)"] --> D2["CG : yG = Σ Ai yi / Σ Ai"]
    D2 --> D3["Steiner : I = Σ (I propre + Ai Δi²)"]
    D3 --> D4{"Axe de symétrie ?"}
    D4 -->|"oui"| D5["API = cet axe et sa<br/>perpendiculaire au CG"]
    D4 -->|"non"| D6["Calculer Ixy, puis<br/>tan 2α = 2 Ixy / (Iy − Ix)"]
    D6 --> D7["I1 et I2, contrôle :<br/>I1 + I2 = Ix + Iy"]
    D5 --> D8["W = I / v max<br/>i = √(I / A)"]
    D7 --> D8

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    class D8 ok
```

Rectangle : $bh^3/12$, la dimension au cube étant celle **perpendiculaire à l'axe**. Disque : $\pi d^4/64$. Tube rectangulaire : extérieur moins intérieur.

Cours : [[Caractéristiques des sections]]

## Fiche E - Section à deux matériaux

```mermaid
flowchart TD
    E1{"Sollicitation ?"}
    E1 -->|"N centré"| E2["Même ε dans les deux :<br/>ε = N / (Ea Aa + Eb Ab)"]
    E2 --> E3["σa = Ea ε<br/>σb = Eb ε"]
    E1 -->|"M"| E4["Remplacer le matériau 2 :<br/>b fictif = b réel × E2 / E1<br/>(hauteurs inchangées)"]
    E4 --> E5["CG et I* de la<br/>section fictive"]
    E5 --> E6["Navier : σ* = M y / I*"]
    E6 --> E7["Matériau 1 : σ = σ*<br/>Matériau 2 : σ = σ* × E2 / E1"]
    E3 --> E8["Vérifier chaque matériau<br/>avec sa propre résistance"]
    E7 --> E8
    E8 --> E9["Charge ou portée maximale :<br/>garder la plus petite"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    class E9 ok
```

**Piège** : oublier de revenir aux contraintes réelles dans le matériau remplacé. Pour le béton, tester la **traction** : c'est en général elle qui limite.

Cours : [[Sections composées de deux matériaux]]

## Fiche F - État de contrainte en un point (Mohr)

```mermaid
flowchart TD
    F1["Dessiner l'élément et ses contraintes"] --> F2["A = (σ11, τ) et B = (σ22, −τ)<br/>τ positif si horlogique"]
    F2 --> F3["Centre a = (σ11 + σ22) / 2<br/>Rayon R = √(((σ11 − σ22) / 2)² + τ²)"]
    F3 --> F4{"Que cherche-t-on ?"}
    F4 -->|"contraintes principales"| F5["σ1 = a + R, σ2 = a − R<br/>τ max = R"]
    F4 -->|"une facette inclinée"| F6["Pôle : depuis A, parallèle<br/>à la facette de A"]
    F6 --> F7["Depuis le pôle, parallèle à la facette<br/>voulue : on lit (σ, τ)"]
    F5 --> F8{"Matériau ?"}
    F8 -->|"ductile"| F9["Tresca : σ1 − σ2 ≤ Re<br/>(si σ1 et σ2 de signes opposés)<br/>ou von Mises"]
    F8 -->|"fragile"| F10["σ1 ≤ Rr"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    class F7,F9,F10 ok
```

**Pièges** : tracer des parallèles **à la facette**, jamais à sa normale. Tourner de $\alpha$ sur l'élément, c'est tourner de $2\alpha$ sur le cercle.

Si $\sigma_1$ et $\sigma_2$ sont de même signe, la troisième contrainte principale (nulle) intervient : Tresca devient $\max(|\sigma_1|, |\sigma_2|) \le R_e$.

Cours : [[Cercle de Mohr]], [[Critères de résistance]]

## Fiche G - Hooke, allongements, encoche, chaudières

```mermaid
flowchart TD
    G1{"Type de problème ?"}
    G1 -->|"barre sous N"| G2["ΔL = N L / (E A)<br/>ou intégrale si N ou A varie"]
    G1 -->|"réservoir mince sous p"| G3["σ circonf. = p r / e<br/>σ longit. = p r / (2e) si fermé"]
    G3 --> G4["Hooke 2D : ε, puis ΔR et ΔL"]
    G1 -->|"bloc dans une encoche"| G5{"Le bloc touche-t-il<br/>la paroi ?"}
    G5 -->|"pas encore"| G6["σx = 0<br/>εx = ν p / E"]
    G5 -->|"oui"| G7["εx imposé = jeu / L<br/>σx = E εx − ν p"]
    G6 --> G8["Contact quand εx = jeu / L :<br/>on en tire p"]
    G8 --> G7
    G7 --> G9["εy = (σy − ν σx) / E<br/>puis hauteur et force sur la paroi"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    class G2,G4,G9 ok
```

L'idée générale : **dans chaque direction, on connaît soit $\sigma$ (bord libre : $\sigma = 0$), soit $\varepsilon$ (bord bloqué)**. Hooke donne l'autre.

**Piège** : avec deux blocs, chacun touche à une pression différente. Celui qui a le plus grand $\nu/E$ touche en premier. Refaire le test pour chaque bloc.

Cours : [[Traction-compression et loi de Hooke]]

## Fiche H - Flèches et rotations

```mermaid
flowchart TD
    H1["Tracer M et l'allure de la déformée"] --> H2{"Le cas est-il<br/>dans le formulaire ?"}
    H2 -->|"oui"| H3["Lire f et φ"]
    H2 -->|"non, poutre simple"| H4["Intégrer v'' = −M / (EI) deux fois,<br/>constantes par les appuis"]
    H2 -->|"non, structure"| H5["Partir d'un point fixe et découper<br/>en tronçons rectilignes"]
    H5 --> H6["Tronçon i seul déformable,<br/>tout le reste rigide"]
    H6 --> H7["Transporter les efforts au bout<br/>du tronçon : force + couple"]
    H7 --> H8["Formulaire : fi et φi"]
    H8 --> H9["Effet au point visé :<br/>fi + φi × bras de levier"]
    H9 --> H10{"Encore un<br/>tronçon ?"}
    H10 -->|"oui"| H6
    H10 -->|"non"| H11["Sommer séparément :<br/>vertical, horizontal, rotations"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    class H3,H4,H11 ok
```

| Cas | $\varphi$ | $f$ |
| --- | --- | --- |
| Console, couple $M$ en bout | $ML/EI$ | $ML^2/2EI$ |
| Console, $P$ en bout | $PL^2/2EI$ | $PL^3/3EI$ |
| Console, $p$ uniforme | $pL^3/6EI$ | $pL^4/8EI$ |
| Bi-appuyée, $P$ au milieu | $PL^2/16EI$ | $PL^3/48EI$ |
| Bi-appuyée, $p$ uniforme | $pL^3/24EI$ | $5pL^4/384EI$ |
| Bi-appuyée, couple $M$ à une extrémité | $ML/3EI$ (côté $M$), $ML/6EI$ (autre côté) | $ML^2/16EI$ (milieu) |

- **Bras de levier** : une rotation $\varphi$ déplace un point **perpendiculairement** au segment qui le relie au centre de rotation. Un écart horizontal donne un déplacement vertical, un écart vertical un déplacement horizontal.
- **Tronçon sur deux appuis suivi d'un porte-à-faux** : la rotation à l'appui, multipliée par la longueur du porte-à-faux, s'ajoute à la flèche de console.
- **Torsion** : $\psi = M_tL/(GI_t)$, déplacement $\psi \times d$.
- **Annuler un déplacement** : calculer l'effet de chaque charge séparément, écrire que la somme est nulle, résoudre.

Cours : [[Calcul de flèches]]

## Fiche I - Flambement et second ordre

```mermaid
flowchart TD
    I1["Dans chaque plan : appuis, K,<br/>L fl = K L"] --> I2["Ncr = π² E I / L fl²<br/>avec le I de ce plan"]
    I2 --> I3{"N inférieur au plus<br/>petit Ncr ?"}
    I3 -->|"non"| I4["Flambement"]
    I3 -->|"oui"| I5{"La barre est-elle<br/>aussi fléchie ?"}
    I5 -->|"non"| I6["Vérifier N / A ≤ Re"]
    I5 -->|"oui"| I7["f0 au 1er ordre<br/>(fiche H)"]
    I7 --> I8["f2 = f0 / (1 − N / Ncr)<br/>Ncr du plan de flexion"]
    I8 --> I9["M2 = M0 + N f2"]
    I9 --> I10["σ = N / A ± M2 / W<br/>comparer à Re"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    classDef ko fill:#fecaca,stroke:#b91c1c,color:#111
    class I6,I10 ok
    class I4 ko
```

| Appuis | Nœuds fixes latéralement | Nœuds déplaçables |
| --- | --- | --- |
| rotule - rotule | $K = 1$ | mécanisme |
| encastrement - rotule | $K = 0{,}7$ | $K = 2$ (rotation bloquée d'un seul côté) |
| encastrement - encastrement | $K = 0{,}5$ | $K = 1$ |
| encastrement - libre | — | $K = 2$ |

**Portique** : chercher d'abord si la traverse peut se déplacer latéralement. Si rien ne l'empêche, le mode à nœuds déplaçables est le plus défavorable. Répartir ensuite la charge entre les colonnes ($N = qL/2$ pour deux colonnes symétriques).

**Pièges**

- La flexion ne change pas $N_{cr}$, mais elle change $\sigma$.
- Deux $N_{cr}$ différents servent : le **plus petit** pour la stabilité, celui du **plan de flexion** pour l'amplification.
- $I$ en cm⁴, $E$ en kN/cm², $L$ en **cm** : tout convertir avant.

Cours : [[Second ordre et flambement]]

## Fiche J - Basculement et noyau central

```mermaid
flowchart TD
    J1{"Quelle question ?"}
    J1 -->|"l'objet se renverse-t-il ?"| J2["Pivot : bord de la base<br/>du côté de la charge"]
    J2 --> J3["M renversant et M stabilisant<br/>autour de ce pivot"]
    J3 --> J4{"M stabilisant ≥<br/>M renversant ?"}
    J4 -->|"oui"| J5["Stable"]
    J4 -->|"non"| J6["Bascule : augmenter ou éloigner<br/>le contrepoids, élargir la base"]
    J1 -->|"section sans traction ?"| J7["Excentricité e = M / N"]
    J7 --> J8["Rectangle, un seul axe : e ≤ h/6<br/>Deux axes : 6 ey / h + 6 ez / b ≤ 1<br/>Disque : e ≤ R/4"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    classDef ko fill:#fecaca,stroke:#b91c1c,color:#111
    class J5,J8 ok
    class J6 ko
```

Ici $e_y$ est mesuré selon $h$ et $e_z$ selon $b$ : la condition sur deux axes décrit le losange de diagonales $h/3$ et $b/3$.

Cours : [[Sollicitations composées]] (noyau central), [[Critères de résistance]] (états limites)

## Anciennes questions d'examen

Refaire la question avec la fiche, puis comparer.

| Question | Fiches | Résultats à retrouver |
| --- | --- | --- |
| 2005-06 S1 Q2, blocs verre et aluminium dans une encoche ([[TP06_Hooke.pdf\|corrigé]]) | G | contact à $p = 212$ MPa (alu) puis $273$ MPa (verre) ; à $400$ MPa : $h = 99{,}4$ mm, $F \approx 4500$ N |
| 2007-08 S1 Q2, colonne HE 320 B ([[TP11_soll.combinées.pdf#page=8\|corrigé]]) | A, D, C | $\sigma_{VM}$ = 149, 198 et 132 MPa |
| 2007-08 S2 Q1, portique avec barre inclinée ([[Cahier de TP - 15 seances.pdf#page=16\|énoncé]]) | A | sans corrigé dans le dossier, voir ci-dessous |
| 2010-11 S2 Q1, structure à rotule ([[2019 - Synthèse.pdf#page=5\|corrigé]]) | A | $V_F = 4$ kN, $H_A = -6$ kN, $V_A = 14$ kN, $M_A = -49$ kN·m |
| 2010-11 S2 Q2, tube coudé rectangulaire ([[TP11_soll.combinées.pdf#page=4\|corrigé]]) | A, D, C | $\sigma_{VM}$ = 34,9 ; 69,8 et 12,0 MPa |
| 2010-11 S2 Q3, HE 160 B comprimé et fléchi ([[TP15_Flambement.pdf\|corrigé]]) | I, H, C | $N_{cr}$ = 350 et 125 kN ; $f_2 = 9{,}86$ cm ; $M_2 = 2986$ kN·cm ; $\sigma = -11{,}4$ et $+7{,}7$ kN/cm² |
| 2011-12 S2 Q1, console coudée, annuler $v_A$ ([[TP14_Flèche.pdf\|corrigé]]) | H | $M = 28$ kN·m ; $\mu_A = 0{,}72$ cm ; $\omega_A = -0{,}0054$ rad |
| 2012-13 S1 Q2, structure à rotule, annuler $\Delta_D$ ([[TP14_Flèche.pdf#page=4\|corrigé]]) | A, H | $\Delta_D = 10Qa^3/(3EI) = 6{,}4$ cm ; $P = 15$ kN |
| 2012-13 S1 Q3, structure à rotule ([[TP02_MNT.pdf\|corrigé]]) | A | $V_D = -7{,}5$, $H_A = 15$, $V_A = 27{,}5$ kN ; $M_A = -50$ kN·m ; en C : 30, 45 et $-15$ kN·m |
| 2012-13 S2 Q2, poutre ABCD ([[2019 - Synthèse.pdf#page=8\|corrigé]]) | H | $v_D = \dfrac{7qa^4}{24EI} + \dfrac{Pa^2b}{EI} + \dfrac{8Pa^3}{3EI} \approx 3$ cm ; $\varphi_D \approx 0{,}0113$ rad |
| Grue à tour ([[2019 - Synthèse.pdf#page=38\|énoncé]]) | J | la grue bascule, voir ci-dessous |

### 2007-08 S2 Q1 : solution

> [!note] Calcul fait pour cette note, sans corrigé officiel pour comparer.

BF est une barre bi-articulée non chargée : elle ne reprend que $N$, dans la direction $(3 ; -4)/5$. Il reste 3 inconnues.

- Moments autour de A : $7\cdot5 + 12\cdot2 + 7\cdot5{,}5 = N_{BF}\,(3\cdot0{,}8 + 4\cdot0{,}6)$, d'où $N_{BF} = 97{,}5/4{,}8 = 20{,}3$ kN (**traction**).
- $H_A = 5{,}19$ kN vers la gauche ; $V_A = 7 + 12 + 16{,}25 = 35{,}25$ kN vers le haut.
- Moments (en valeur absolue) : D côté C, $7$ ; pied de DG, $10{,}5$ ; D côté E, $17{,}5$ ; E côté D, $69{,}5$ ; E côté F, $48{,}75$ ; tête de AE, $20{,}75$ kN·m. Dans CDEF, c'est la fibre **supérieure** qui est tendue.
- Contrôle aux nœuds : $7 + 10{,}5 = 17{,}5$ en D ; $48{,}75 + 20{,}75 = 69{,}5$ en E.

### Grue à tour : attention au corrigé

La base fait 5 m, la charge de 40 kN est à 30 m du mât, donc à $27{,}5$ m du bord droit de la base.

- Renversant : $40 \times 27{,}5 = 1100$ kN·m. La synthèse 2019 écrit $700$ : c'est une erreur de calcul.
- Stabilisant : $14{,}2\,P = 426$ kN·m avec $P = 30$ kN (distances reprises de la synthèse 2019).
- La grue bascule. Il faudrait $P \ge 1100/14{,}2 = 77{,}5$ kN par bloc, et non $49{,}3$. Déplacer tous les blocs à l'extrémité gauche de la base ($5P \times 5 = 750$ kN·m) ne suffit pas non plus.

## Avant de rendre la copie

1. **Unités** cohérentes : 1 kN/cm² = 10 MPa ; 1 MPa = 1 N/mm² ; 1 kN·m = 100 kN·cm = 10⁶ N·mm.
2. **Équilibre** global vérifié avec une équation de moment non utilisée.
3. **Signes** cohérents avec la déformée dessinée.
4. **Ordre de grandeur** : pour un acier courant, $\sigma$ de quelques dizaines à quelques centaines de MPa ; flèche de l'ordre du mm ou du cm.
5. **Réponse complète** : valeur, unité, sens (↓, →, traction ou compression) et conclusion (« résiste » ou non).
6. **Bloqué sur une sous-question ?** Poser une valeur littérale et continuer avec la méthode.
