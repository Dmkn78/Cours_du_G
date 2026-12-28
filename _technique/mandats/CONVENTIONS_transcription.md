# Conventions de transcription (A01) et de vérification (A02)

> **Chemins** : ce mandat a été écrit avant le rangement par matière. Sources `.tex` : « Sources LaTeX » de chaque matière ; gabarit : `_technique/gabarit/` ; outils : `_technique/outils/` ; compilation : `_technique/build/` ; rapports : `_technique/verifications/` ; transcriptions : « Transcriptions » de chaque matière.

| ID | Fichier source (`00_pdfs_source/`) | Pages | Contenu | Transcription |
|---|---|---|---|---|
| S01 | Document de D(9).pdf | 2 | Programme officiel de révision MF1 2026-2027 (code couleur) | S01_programme_revision.md |
| S02 | Document de D(1).pdf | 92 | MF1, partie introductive (diapos 2016-2017) | S02_MF1_introduction.md |
| S03 | Document de D(2).pdf | 246 | MF1, partie 1 : actions et portefeuilles | S03_MF1_partie1_actions_portefeuilles.md |
| S04 | Document de D.pdf | 81 | MF1, partie 2 : obligations et taux | S04_MF1_partie2_obligations_taux.md |
| S05 | Document de d(10).pdf | 25 | Mathématiques financières, séances 1 et 2 | S05_MathsFi_seances_1_2.md |
| S06 | Document de d(6).pdf | 11 | Mathématiques financières, séance 3 (obligations) | S06_MathsFi_seance_3.md |
| S07 | Document de d(8).pdf | 4 | Mathématiques financières, liste d'exercices | S07_MathsFi_exercices.md |
| S08 | Document de D(3).pdf | 14 | Mathématiques financières, TD corrigés | S08_MathsFi_TD_corriges.md |
| S09 | Document de D(5).pdf | 2 | Mathématiques financières, examen du 5/1/2026 | S09_MathsFi_examen_2026.md |
| S10 | Document de d(7).pdf | 6 | Mathématiques financières, corrigé de l'examen | S10_MathsFi_corrige_examen.md |
| S11 | Document de D(4).pdf | 15 | Analyse financière (notes de cours) | S11_Analyse_financiere.md |

## Règles
1. **L'image de la page fait foi.** La couche texte du PDF (`Sxx.txt`) perd les formules, les ligatures, les couleurs, et le contenu entier des diapos S03/S04 : elle sert d'aide, jamais de preuve. Chaque page est lue en image.
2. Une section par page : `## Page N — <titre de la diapo ou de la section>`. Aucune page sautée, même vide ou identique à la précédente (l'indiquer en une ligne).
3. Texte **intégral et fidèle** (pas de résumé, pas de reformulation, pas d'ajout). Conserver titres, listes, gras utiles, numéros d'équations (`\tag{3}`).
4. Formules en LaTeX : `$...$` en ligne, `$$...$$` en bloc. Notations de la source conservées à l'identique (lettres, indices, tildes, soulignés), virgule ou point décimal comme dans la source.
5. **Ne jamais corriger la source en silence.** Si la source semble fausse, transcrire ce qui est écrit puis ajouter : `> [NOTE p. N : la source écrit …, on attendrait …]`.
6. Incertitude de lecture : `[INCERTAIN p. N : …]`. Zone illisible : `[ILLISIBLE p. N]`. Ne rien inventer.
7. Tableaux en Markdown. Couleurs porteuses de sens (rouge/vert de S01) explicitées en toutes lettres.
8. Figures, graphiques et schémas : découpés dans la page avec `outils/decouper_figure.py`, enregistrés dans `01_transcriptions_md/images/Sxx_pNNN_<mot-cle>.png`, insérés à leur place `![description](images/…)`, suivis d'une ligne `*Figure : description, axes, valeurs lisibles.*` Pas d'image pour du texte ou des formules simples.
9. En-têtes et pieds répétés (logo, université, numéro de diapo, plan de navigation) : omis, signalé une seule fois en tête de fichier.
10. En-tête de fichier : ID, fichier source, nombre de pages, date, statut `NON VÉRIFIÉ` (seul l'orchestrateur change le statut).
