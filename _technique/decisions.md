# Décisions

| # | Décision | Pourquoi |
|---|---|---|
| D1 | Travail dans `Cours_du_G`, sur la branche `claude/beautiful-dirac-se9x1z` | Demande explicite ; le dépôt `home` n'est pas touché. |
| D2 | Les PDF sources, les transcriptions, les rapports de vérification et la demande originale ne sont **pas publiés** tant que le dépôt est public (`.gitignore`) | La mission interdit la publication en ligne, et ces documents appartiennent aux enseignants. Si le dépôt passe en privé, il suffit de retirer le bloc du `.gitignore`. |
| D3 | Les fichiers de l'archive sont classés d'après leur contenu, avec un identifiant S01 à S11 | Les noms d'origine (« Document de D(5) ») sont mélangés et n'indiquent ni la matière ni l'ordre. |
| D4 | L'archive contient **trois matières** : Marchés Financiers 1 (S01 à S04), Mathématiques financières (S05 à S10), Analyse financière d'entreprise (S11) | Constat à la lecture. Les fiches indiquent toujours de quelle matière elles relèvent. |
| D5 | Les fiches Marchés Financiers suivent le **programme officiel de révision** (S01) : parties en rouge exclues, parties en vert traitées comme bonus | C'est la seule preuve directe de ce qui peut tomber. Le temps de révision va d'abord au contenu évaluable. |
| D6 | Le profil d'examen (questions difficiles sur la duration, la sensibilité, la convexité et la courbe des taux) est une **hypothèse de travail** | Il repose sur un témoignage. Éléments qui vont dans son sens : l'examen de maths fi du 5/1/2026 demande de définir la convexité et de justifier sa mesure, et sa question IV porte sur la revente d'une obligation. |
| D7 | Une transcription se fait en lisant l'image de chaque page, pas par OCR automatique | Le contenu des diapos S03 et S04 est en image, et la couche texte des autres PDF détruit les formules. |
| D8 | S03 (246 pages) est transcrit et vérifié en trois lots, puis assemblé en un seul fichier | Un seul agent n'aurait pas pu lire 246 images avec la même attention du début à la fin. |
| D9 | Un sous-agent ne traite qu'un seul cours | Demande explicite. |
| D10 | Une erreur de la source est transcrite telle quelle et signalée ; les fiches donnent la version juste et préviennent de l'écart | Le lecteur ne doit ni apprendre une coquille, ni être surpris par le polycopié. |
| D11 | Deux conventions de convexité coexistent selon les cours ; les fiches les nomment séparément et donnent le passage de l'une à l'autre | C'est un piège de calcul : facteur $(1+i)^2$. |
| D12 | Ce qui dépasse le cours (par exemple les moindres carrés sur la courbe) est marqué « hors cours » | Demandé par la mission, mais absent ou peu développé dans les sources. |
| D13 | Les TD de Marchés Financiers 1 sont signalés comme manquants (README, fiche 00) | Le programme les exige, mais l'archive ne contient que ceux de maths financières. |
| D14 | Chaque fiche passe par un audit indépendant, une correction, puis une contre-vérification | Le premier tour a trouvé 3 constats critiques et 49 importants, y compris dans les fiches écrites par l'orchestrateur. |
| D15 | Les rapports de vérification de S01 et S02 ne sont pas archivés | Le mode automatique a refusé leur écriture au vérificateur. Leur verdict est connu (validées, zéro divergence critique) ; seul le demandeur peut autoriser leur écriture. |
| D16 | Un dossier par matière, un sous-dossier par chapitre ; le cours et ses fiches côte à côte, avec des noms lisibles | Demande explicite : l'ancienne organisation (`output_PDF/`, `00_pdfs_source/`…) n'était pas intuitive. |
| D17 | Les numéros de fiches sont conservés | Les fiches se renvoient les unes aux autres par leur numéro, et des exemplaires circulent déjà. |
| D18 | Les fiches 01 à 05 et 18 sont copiées dans deux dossiers | Elles servent à deux matières ; `publier.py` tient les copies à jour depuis une source unique. |
| D19 | Fiche 19 : prédictions d'examen de Mathématiques financières, présentées comme des hypothèses | Demande explicite. Un seul sujet connu dans la matière : les probabilités sont des jugements. L'analyse détaillée reste en local (`verifications/predictions/`). |
| D20 | Exercices inédits : un livret d'énoncés et un livret de correction par matière | Demande explicite. Énoncés sans indice ; indices en page 1 de la correction. Chaque livret a été conçu par un agent, résolu à l'aveugle par un autre, puis corrigé. La nouveauté est jugée par rapport aux documents disponibles seulement. |

## Découpage des fiches

| N° | Fiche | Matière | Sources |
|---|---|---|---|
| 00 | Synthèse globale Marchés Financiers – Théorie | MF1 | S01 à S04 |
| 01 | Obligation à taux fixe : flux, prix, taux actuariel, coupon couru | MF1 + maths fi | S04 I.1, S06 III.1 |
| 02 | Courbe des taux zéro-coupon | MF1 + maths fi | S04 III.1-2, S06 III.1 |
| 03 | Taux à terme implicites | MF1 + maths fi | S04 III.3, S06 III.1 |
| 04 | Duration et sensibilité | MF1 + maths fi | S04 II.1, S06 III.2 |
| 05 | Convexité et approximations du prix | MF1 + maths fi | S04 II.1, S06 III.2 |
| 06 | Risque de crédit et spread | MF1 | S04 II.2 |
| 07 | Taux flottant, indexées, clauses optionnelles | MF1 | S04 I.2 |
| 08 | Marché : équilibre, arbitrage, efficience, liquidité | MF1 | S02 partie 3 |
| 09 | Actions et indices | MF1 | S03 I |
| 10 | Choix dans l'incertain, espérance-variance | MF1 | S03 II.1-2 |
| 11 | Frontière efficiente et diversification | MF1 | S03 II.3-5 |
| 12 | MEDAF | MF1 | S03 III.1 |
| 13 | APT | MF1 | S03 III.2 |
| 14 | Performance, gestion collective, gestion dynamique (bonus) | MF1 | S03 IV |
| 15 | Intérêts, emprunts, VAN, TRI | Maths fi | S05, S07, S08 |
| 16 | Annales : examen 2026 décortiqué et exercices types | Maths fi | S07 à S10 |
| 17 | Analyse financière d'entreprise | Analyse financière | S11 |
| 18 | Méthode d'analyse financière (obligataire et entreprise) | Transversal | S04, S06, S11 |
| 19 | Prédictions d'examen et sujet blanc | Maths fi | S05 à S10 |
| 20, 21 | Exercices inédits : énoncés, correction | MF1 | S01 à S04 |
| 22, 23 | Exercices inédits : énoncés, correction | Maths fi | S05 à S10 |
| 24, 25 | Exercices inédits : énoncés, correction | Analyse financière | S11 |

Ordre retenu : le bloc obligataire (01 à 07) d'abord, car c'est la priorité de la mission.
