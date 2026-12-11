# Algo - Squelette d'une Q3 solide

Toutes les Q3 de 2023 à 2026 posent les mêmes sous-questions, dans le même ordre. Cet algorithme est le tronc commun ; les notes spécialisées disent quoi faire ensuite. Source : les 8 examens, la fiche « Solides en mouvement plan » du TP 8. Cours : [[Mouvement plan du solide]], [[Méthode - solide]].

## Les étapes

**1. ddl et coordonnées généralisées.** « Un solide en mouvement plan possède au maximum 3 ddl. » Retirer les liaisons : point fixe (2), contact (1), roulement sans glissement (1), point d'attache au mouvement imposé (2). Introduire une coordonnée par mouvement (translation $x$ de $C$ ou position angulaire $\theta$ de $C$, rotation propre $\varphi$), et dire qu'elles sont liées par le RSG.

**2. Repères.** Absolu $(O, \mathbf E_x, \mathbf E_y, \mathbf E_z)$ ; si $C$ tourne autour d'un point, base polaire $(\mathbf e_r, \mathbf e_\theta)$ ; repère lié au solide $(\mathbf e_1, \ldots)$ de [[Vecteur de Poisson]] $\boldsymbol\omega = \dot\varphi\,\mathbf E_z$. Même 3e axe partout.

**3. Vitesses demandées.** Écrire la **position** du point depuis $O$, puis la dériver avec Poisson : $\dot{\mathbf e}_r = \dot\theta\,\mathbf e_\theta$, $\dot{\mathbf e}_1 = \dot\varphi\,\mathbf E_z\wedge\mathbf e_1$.

**4. Roulement sans glissement.** Écrire la vitesse d'un point **quelconque** $P$ du pourtour, $\dot{\mathbf s}_P = \dot{\mathbf s}_C + \boldsymbol\omega\wedge\overrightarrow{CP}$, l'évaluer au point de contact $K$, et égaler à la vitesse du point de l'autre solide en $K$ (nulle si l'autre solide est fixe). Voir [[Roulement sans glissement]].

**5. Forces.** Pour chacune : point d'application, direction, appliquée ou de liaison, conservative ou non, interne ou externe au système. Typiquement : $m\mathbf g$ en $C$ (appliquée, conservative) ; $\mathbf R = N\,\mathbf n + T\,\mathbf t$ en $K$ (liaison, direction inconnue dans le plan).

**6. Théorème I** ([[Théorème I - quantité de mouvement]]). « Explicitez les résultantes » veut dire : écrire $\mathbf N_O = m\dot{\mathbf s}_C$ en fonction des coordonnées, le dériver, et écrire $\mathbf G$ force par force. Projeter sur deux axes.

**7. Théorème II en $C$** ([[Théorème II - moment cinétique]]), axes centrés en $C$ et **parallèles à des axes inertiels**. $\mathbf H_C = J_C\dot\varphi\,\mathbf E_z$ ; $\mathbf M_C = \sum\overrightarrow{CK}\wedge\mathbf F$. Projeter sur $\mathbf E_z$.

**8. Théorème III et conservation de l'énergie** ([[Théorème III - énergie cinétique]]). $T_O = \frac12m\Vert\dot{\mathbf s}_C\Vert^2 + \frac12J_C\dot\varphi^2$. Puissances : poids $-dV/dt$ ; réaction en RSG sur un support fixe : $\mathbf R\cdot\dot{\mathbf s}_K = 0$. Justifier « l'énergie est-elle conservée ? » par le calcul de **chaque** puissance.

**9. Indépendance.** Si on demande de montrer que I, II et III ne sont pas indépendants : multiplier I par $\dot{\mathbf s}_C$, II par $\dot\varphi$, additionner, utiliser le RSG pour annuler $T(\dot x + a\dot\varphi)$ (août 2024).

**10. Équation du mouvement.** Éliminer $\varphi$ par le RSG, $T$ par le théorème II, puis réduire à une seule variable. Ou dériver l'intégrale première d'énergie.

**11. Exploitation.** Selon la question :
- loi du mouvement : résoudre l'EDO, constantes par les conditions initiales ;
- petites oscillations : [[Algo - Solide qui oscille en roulant]] ;
- validité du RSG, glissement : [[Algo - Roulement avec glissement et changement de régime]] ;
- équilibre : [[Algo - Équilibre et stabilité]] ;
- choc : [[Algo - Choc et centre de percussion]].

## Quel théorème pour quoi

| Objectif | Outil | Remarque |
| --- | --- | --- |
| Translation, réactions | Th. I | 2 projections au plus |
| Rotation, éliminer des forces | Th. II en $C$ ou en un point fixe | choisir le point qui annule les moments inconnus |
| Relation position-vitesse | Th. III, si énergie conservée | ne donne pas les réactions |

## Pièges d'examen

- Le moment cinétique est proportionnel à $\dot\varphi$, le théorème fait apparaître $\ddot\varphi$.
- $\mathbf a\wedge\mathbf b$ : position **puis** force. Tracer les angles pour obtenir les sinus et cosinus avec le bon signe.
- Ne jamais écrire le théorème II en un point mobile quelconque.
- Vérifier les dimensions des deux membres (un moment : $ML^2T^{-2}$).
