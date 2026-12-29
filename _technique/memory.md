# Reprise : lire ce fichier en premier, puis progress.md

- **État** : mission terminée. 19 fiches validées (00 à 18), rangées par matière et par chapitre ; fiche 19 (prédictions d'examen) ajoutée ensuite, auditée une fois. Livrets 20 à 25 : exercices inédits, énoncés et correction, par matière.
- **Où** : dépôt `Cours_du_G`, branche `claude/beautiful-dirac-se9x1z`. Ne pas toucher au dépôt `home`.
- **Organisation** : trois dossiers de matière à la racine ; tout le reste est dans `_technique/`.
- **Quelle fiche va où** : `plan_des_fiches.tsv` (source, nom du PDF, dossiers de destination).
- **Anciens noms des cours** : `correspondance_fichiers_origine.md`. Dans les rapports, S01 à S11 désignent les documents d'origine (table dans `mandats/CONVENTIONS_transcription.md`).
- **Confidentialité** : dépôt public. Le `.gitignore` ne laisse passer que les PDF nommés « Fiche … » ou « Exercices inédits … ». Les cours, transcriptions, rapports et la demande originale restent en local. Ne pas nommer les enseignants dans les fichiers publiés.

## Pour modifier une fiche

1. Modifier le `.tex` dans le dossier « Sources LaTeX » de la matière.
2. `_technique/outils/compiler.sh 04` (numéro de la fiche).
3. Contrôler les pages : `python3 _technique/outils/planche.py _technique/build/04_duration_sensibilite.pdf planche.png`. Recalculer tout nombre modifié.
4. `_technique/outils/publier.py 04` : copie le PDF dans tous ses dossiers.

Paquets nécessaires (Ubuntu) : texlive-latex-extra, texlive-pictures, texlive-fonts-extra, texlive-lang-french, texlive-science, texlive-plain-generic, latexmk, cm-super, poppler-utils.

## Suites possibles

- Ajouter les TD de Marchés Financiers s'ils sont fournis.
- Si le dépôt passe en privé : retirer le bloc « Contenu NON publié » du `.gitignore` et tout committer.
