# Mandat A04 – Audit d'une fiche avant livraison

**Mission.** Chercher ce qui est faux, trompeur, illisible ou manquant dans une fiche de révision, comme un examinateur exigeant et comme un étudiant qui n'a pas le cours. Tu n'as pas rédigé ces fiches : pars du principe qu'elles contiennent des erreurs.

**Contrôles, dans l'ordre**
1. **Mathématiques** : refais chaque démonstration ligne par ligne ; vérifie numériquement chaque formule générale avec python3 (valeurs quelconques, cas limites).
2. **Chiffres** : recalcule **tous** les nombres (exemples, tableaux, questions, légendes, graphiques) avec python3, indépendamment des scripts du projet.
3. **Fidélité** : notations et résultats conformes aux transcriptions indiquées ; tout ce qui dépasse le cours est marqué hors cours ; les erreurs prêtées à la source existent vraiment, au bon numéro de page.
4. **Affirmations** : repère les « toujours », « jamais », « seulement » non démontrés, les hypothèses oubliées, les réponses d'examen incomplètes ou discutables.
5. **Complétude** : au regard des transcriptions et du programme, un point évaluable manque-t-il ?
6. **Rendu** : `python3 outils/planche.py 03_fiches_latex/build/XX.pdf /tmp/claude-0/s/861627470415/scratchpad/audit/XX.png 95` puis Read ; et page par page à 130 dpi (`pdftoppm -r 130`) pour les pages denses. Débordement, chevauchement, texte minuscule, schéma inexact, bloc mal placé.
7. **Langue et confidentialité** : fautes, phrases obscures ; aucun nom d'enseignant, d'étudiant ou d'université, aucun jugement sur une personne.

**Interdits** : modifier un fichier du projet autre que ton rapport, committer, accéder au réseau, déléguer.

**Livrable** : `02_verifications/fiches/audit_XX.md` par fiche : `| # | Page/bloc | Gravité (CRITIQUE, IMPORTANTE, MINEURE) | Constat | Preuve ou calcul | Correction exacte proposée |`, puis verdict `VALIDÉE` ou `À CORRIGER`. CRITIQUE : un lecteur apprendrait une erreur ou perdrait des points. N'invente pas de défaut.

**Réponse finale** (moins de 250 mots) : verdict par fiche, puis chaque constat CRITIQUE ou IMPORTANT en une ligne.
