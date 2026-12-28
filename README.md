# Fiches de révision – Marchés Financiers (Théorie)

Dix-neuf fiches de révision en PDF, denses et autonomes, pour préparer l'examen de Marchés Financiers 1 (M1). Elles couvrent aussi deux matières voisines présentes dans les documents de départ : les mathématiques financières et l'analyse financière d'entreprise.

**Les PDF à imprimer sont dans [`output_PDF/`](output_PDF).**

## Par où commencer

1. **00 – Synthèse** : le programme, la carte du cours, l'essentiel de chaque thème, un sujet blanc corrigé.
2. **01**, puis **04 et 05** (duration, convexité), puis **02 et 03** (courbe des taux, taux à terme) : le cœur probable de l'épreuve.
3. Les autres fiches, dans l'ordre de priorité donné en page 1 de la fiche 00.
4. Le sujet blanc de la fiche 00, puis **18** (méthode). La fiche **16** porte sur l'examen de *maths financières* : pour Marchés Financiers, n'en prendre que les questions sur les obligations.

| N° | Fiche | Matière |
|---|---|---|
| 00 | Synthèse globale et sujet blanc | Marchés Financiers 1 |
| 01 | Obligation à taux fixe | Marchés Financiers 1, maths fi |
| 02 | Courbe des taux zéro-coupon | Marchés Financiers 1, maths fi |
| 03 | Taux à terme implicites | Marchés Financiers 1, maths fi |
| 04 | Duration et sensibilité | Marchés Financiers 1, maths fi |
| 05 | Convexité et approximations du prix | Marchés Financiers 1, maths fi |
| 06 | Risque de crédit et spread | Marchés Financiers 1 |
| 07 | Taux flottant, obligations indexées, clauses optionnelles | Marchés Financiers 1 |
| 08 | Équilibre, arbitrage, efficience, liquidité | Marchés Financiers 1 |
| 09 | Actions et indices | Marchés Financiers 1 |
| 10 | Choix dans l'incertain, espérance-variance | Marchés Financiers 1 |
| 11 | Frontière efficiente et diversification | Marchés Financiers 1 |
| 12 | MEDAF | Marchés Financiers 1 |
| 13 | APT | Marchés Financiers 1 |
| 14 | Performance et gestion (avec la partie bonus) | Marchés Financiers 1 |
| 15 | Intérêts, emprunts, VAN et TRI | Maths fi |
| 16 | Annales et exercices types | Maths fi |
| 17 | Analyse financière d'entreprise | Analyse financière |
| 18 | Méthode d'analyse financière | Transversal |

## Lire une fiche

Chaque point clé est un bloc autonome, et une couleur correspond à un rôle.

| Bloc | Rôle |
|---|---|
| Idée | la notion en une phrase |
| Cadre bleu | la formule à connaître |
| Gris, « Démonstration » | ce qu'il faut savoir refaire |
| Vert, « Validité » ou « Contrôle » | les conditions, les vérifications à faire |
| Rouge, « Piège » | l'erreur classique |
| Rouge encadré, « Attention à la source » | une coquille du cours, avec la version juste |
| Ocre, « Question » | une question d'examen, avec la réponse attendue |

`[Hors cours]` signale ce qui dépasse le cours. Le programme officiel de révision fait foi : les parties exclues ne sont pas traitées, ou sont signalées.

## Ce qui manque

Le programme de Marchés Financiers 1 demande de réviser **tous les TD**. Leurs énoncés ne figuraient pas dans les documents de départ : les TD traités ici (fiche 16) sont ceux de maths financières. **Les TD de Marchés Financiers 1 sont à travailler à part.**

## Ce qui est sûr, ce qui est une hypothèse

- **Sûr** : le programme de révision 2026-2027, le contenu des cours et des TD, le sujet de maths fi du 5 janvier 2026.
- **Hypothèse** : une épreuve exigeante, centrée sur la duration, la convexité et la courbe des taux. Elle vient d'un témoignage. Les « questions probables » et le sujet blanc ont été construits pour ces fiches ; ce ne sont pas des sujets officiels.

## Organisation du dépôt

```
output_PDF/              fiches finales
03_fiches_latex/         sources LaTeX, gabarit fiche.sty, mandats de rédaction et d'audit
outils/                  compilation, contrôle visuel, découpe de figures, calculs obligataires
decisions.md             choix faits et raisons
memory.md, progress.md   reprise du travail et avancement
00_pdfs_source/          documents de départ (local uniquement)
01_transcriptions_md/    transcriptions vérifiées, 498 pages (local uniquement)
02_verifications/        rapports de vérification et d'audit (local uniquement)
```

Les trois dossiers « local uniquement » ne sont pas publiés : ce dépôt est public et ces documents reproduisent des cours qui appartiennent à leurs auteurs.

## Recompiler

Il faut une distribution TeX Live avec `latexmk`, `tcolorbox`, `pgfplots`, `XCharter`, `newtx` et `sourcesanspro`. Sous Ubuntu :

```bash
sudo apt-get install -y texlive-latex-extra texlive-pictures texlive-fonts-extra texlive-lang-french texlive-science texlive-plain-generic latexmk cm-super poppler-utils
```

Toutes les fiches :

```bash
outils/compiler.sh
```

Une seule fiche :

```bash
outils/compiler.sh 03_fiches_latex/04_duration_sensibilite.tex
```

Les PDF sortent dans `03_fiches_latex/build/`. Ils passent dans `output_PDF/` après contrôle visuel :

```bash
python3 outils/planche.py 03_fiches_latex/build/04_duration_sensibilite.pdf planche.png
```

## Comment la qualité a été contrôlée

1. **Transcription** : chaque page des 11 documents a été lue en image, car les formules et le contenu de la plupart des diapos ne survivent pas à l'extraction de texte.
2. **Vérification** : un second agent, indépendant, a comparé chaque transcription à sa source. Un test avec six erreurs glissées volontairement a confirmé que ces erreurs sont bien détectées (6 sur 6).
3. **Audit des fiches** : un auditeur indépendant a refait les démonstrations et recalculé les nombres de chaque fiche. Ses constats ont été corrigés, puis recontrôlés.

Malgré ces contrôles, une erreur reste possible. En cas de doute, le cours fait foi.
