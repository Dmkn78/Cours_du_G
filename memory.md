# Reprise : lire ce fichier en premier, puis progress.md

- **État** : mission terminée. 19 fiches validées dans `output_PDF/`.
- **Où** : dépôt `Cours_du_G`, branche `claude/beautiful-dirac-se9x1z`. Ne pas toucher au dépôt `home`.
- **Règles** : `01_transcriptions_md/CONVENTIONS.md` (transcription, local), `decisions.md` (choix et plan des fiches), `03_fiches_latex/fiche.sty` (gabarit), `MANDAT_A03.md` (rédaction), `MANDAT_A04.md` (audit et contre-vérification).
- **Confidentialité** : dépôt public, donc rien des sources, des transcriptions ni des rapports dans un commit (décision D2). Ne pas nommer les enseignants dans les fichiers publiés.
- **Outils** : `outils/compiler.sh` (compilation), `outils/planche.py` (contrôle visuel), `outils/decouper_figure.py` (figures), `outils/obligations.py` (contrôle des chiffres).

## Pour modifier une fiche

1. Modifier le `.tex`, lancer `outils/compiler.sh 03_fiches_latex/XX_nom.tex`.
2. Contrôler toutes les pages avec `outils/planche.py`.
3. Recalculer tout nombre modifié.
4. Copier le PDF de `03_fiches_latex/build/` dans `output_PDF/`.

## Suites possibles

- Ajouter les TD de Marchés Financiers 1 s'ils sont fournis : transcription, vérification, puis une fiche 19.
- Si le dépôt passe en privé : retirer le bloc « Contenu NON publié » du `.gitignore` et committer les trois dossiers locaux.
