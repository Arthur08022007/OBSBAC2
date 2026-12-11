# Méthodes de résolution

Algorithmes de résolution par type d'exercice, tirés des 8 examens corrigés de 2023 à 2026 (`support de cours/examens/`) et du recueil des TP 1 à 11 (`support de cours/TPs/`). Chaque note donne les étapes dans l'ordre, un exemple d'examen résolu et les pièges. Retour au cours : [[MECA0003-2 - Mécanique rationnelle]].

## Forme de l'examen

4 heures, sans calculatrice, trois questions :

- **Q1 théorie** : définitions et démonstrations du livre, souvent sur la toupie ou le gyroscope ;
- **Q2 point matériel** : surface de révolution, force centrale ou masse variable ;
- **Q3 solide** : un solide qui roule, découpé en 8 à 12 sous-questions qui suivent toujours le même ordre.

## Reconnaître le type

**Q1** → [[Algo - Question de théorie]]

**Q2, point matériel.** Que fait le point ?
- Il n'est guidé par rien → [[Algo - Mouvement libre du point]]
- Il est relié à un ressort, avec amortissement ou frottement sec → [[Algo - Oscillateur]]
- Sa masse varie (fusée, glaçon, boule de neige) → [[Algo - Système à masse variable]]
- Il glisse sur une courbe fixe (cercle, cardioïde) → [[Algo - Guidage sur une courbe fixe]]
- Il glisse sur une surface de révolution (cône, paraboloïde, sphère) → [[Algo - Guidage sur une surface de révolution]]
- Il glisse sur une courbe qui tourne → [[Algo - Guidage sur une courbe mobile]]
- Il est attiré par un point fixe → [[Algo - Force centrale]]

**Q3, solide.** Toujours commencer par le [[Algo - Squelette d'une Q3 solide]], puis :
- on doit d'abord calculer $C$ ou $\mathbf J$, ou équilibrer un rotor → [[Algo - Centre et tenseur d'inertie]]
- il roule sur un plan, un cylindre ou un rail fixe → [[Algo - Solide qui roule sur un profil fixe]]
- il bascule en roulant (base en arc de cercle), on demande une période → [[Algo - Solide qui oscille en roulant]]
- on ne sait pas s'il glisse, ou il change de régime → [[Algo - Roulement avec glissement et changement de régime]]
- on le frappe (choc, « quels que soient $\mu$ et $F$ ») → [[Algo - Choc et centre de percussion]]
- son support bouge de façon imposée (barre qui tourne, grande roue) → [[Algo - Solide sur un support en mouvement imposé]]
- deux corps mobiles interagissent → [[Algo - Système de plusieurs solides]]

**En fin d'exercice**, « équilibres et stabilité » → [[Algo - Équilibre et stabilité]]

## Examens de 2023 à 2026

| Session | Q1 | Q2 | Q3 |
| --- | --- | --- | --- |
| [[ExamenMecaJa23.pdf\|Janvier 2023]] | forces de cohésion, équilibrage | [[Algo - Guidage sur une courbe fixe\|point sur un cercle, décollement]] | [[Algo - Système de plusieurs solides\|monocycle sur planche basculante]], stabilité |
| [[ExamenMecaSe23_mmm.pdf\|Août 2023]] | dimensions, spin de la toupie | [[Algo - Système à masse variable\|fusée]] | [[Algo - Solide qui roule sur un profil fixe\|crayon sur un cylindre]], angle de glissement |
| [[ExamenMecaJa24_mmm.pdf\|Janvier 2024]] | $\mathbf H_C = \mathbf J_C\cdot\boldsymbol\omega$, axes principaux | [[Algo - Guidage sur une surface de révolution\|paraboloïde]] | [[Algo - Solide qui oscille en roulant\|cheval à bascule]], [[Algo - Choc et centre de percussion\|choc]] |
| [[ExamenMecaSe24_mmm.pdf\|Août 2024]] | gyroscope, précession uniforme | [[Algo - Guidage sur une surface de révolution\|cône]] | [[Algo - Solide qui roule sur un profil fixe\|disque et ressort sur plan incliné]] |
| [[Meca_Ja25.pdf\|Janvier 2025]] | équations d'Euler | [[Algo - Système à masse variable\|glaçon qui fond]] | [[Algo - Solide qui roule sur un profil fixe\|mobile sur un rail]] puis [[Algo - Roulement avec glissement et changement de régime\|glissement sur un plan]] |
| [[ExamenMeca_Se25_public.pdf\|Août 2025]] | toupie, intégrales premières | [[Algo - Force centrale\|force en $r^{-3}$]] | [[Algo - Solide qui oscille en roulant\|demi-disque lesté]], stabilité |
| [[ExamenMecaJa26_pubmmm.pdf\|Janvier 2026]] | solide de révolution sous pesanteur | [[Algo - Force centrale\|force en $r^{-1}$]] | [[Algo - Solide sur un support en mouvement imposé\|disque sur barre tournante]] |
| [[ExamenMecaSe26_pub.pdf\|Août 2026]] | gyroscope, couple de précession | [[Algo - Guidage sur une surface de révolution\|intérieur d'une sphère]] | [[Algo - Solide sur un support en mouvement imposé\|nacelle de grande roue]] |

Tendances : la Q2 « surface de révolution » est tombée 3 fois et la force centrale 2 fois. En Q3, le solide qui roule est systématique ; la question finale porte sur la validité du RSG, la période des petites oscillations ou la stabilité. Les examens plus anciens (2011-2018) sont listés dans la note du cours.

## TP et types d'exercice

| TP | Contenu | Algorithme |
| --- | --- | --- |
| 1 | chute, milieu résistif, projectile, particule chargée | [[Algo - Mouvement libre du point]] |
| 2 | amortissement fluide, frottement sec | [[Algo - Oscillateur]] |
| 3 | boule de neige, fusée | [[Algo - Système à masse variable]] |
| 4 | cardioïde, cône, méthode des perturbations | [[Algo - Guidage sur une courbe fixe]], [[Algo - Guidage sur une surface de révolution]], [[Algo - Équilibre et stabilité]] |
| 5 | cardioïde en rotation | [[Algo - Guidage sur une courbe mobile]] |
| 6 | force centrale, deux particules et une corde | [[Algo - Force centrale]] |
| 7 | centres et tenseurs d'inertie | [[Algo - Centre et tenseur d'inertie]] |
| 8 | échelle contre un mur | [[Algo - Squelette d'une Q3 solide]], [[Algo - Système de plusieurs solides]] |
| 9 | sphère sur sphère, disque sur prisme mobile | [[Algo - Solide qui roule sur un profil fixe]], [[Algo - Système de plusieurs solides]] |
| 10 | disque contre cerceau | [[Algo - Roulement avec glissement et changement de régime]] |
| 11 | nacelle sous câble accéléré, barre et bille | [[Algo - Solide sur un support en mouvement imposé]], [[Algo - Équilibre et stabilité]] |

## Réflexes valables partout

1. Dessin dans une configuration quelconque, avec tous les repères et leur vecteur de Poisson.
2. Forces classées : appliquée ou de liaison, conservative ou non, point d'application.
3. Newton ou les théorèmes généraux **sous forme vectorielle** d'abord, projection ensuite.
4. Éliminer les réactions avant d'intégrer ; les retrouver ensuite par projection.
5. Constantes par les conditions initiales, contrôle des dimensions et d'un cas limite.
6. Vérifier les hypothèses : contact ($N\ge 0$), adhérence ($\vert T\vert\le\mu_sN$), signe de la vitesse de glissement.
