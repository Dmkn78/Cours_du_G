#!/usr/bin/env python3
"""Copie les PDF compilés dans les dossiers des matières, selon plan_des_fiches.tsv.
Usage : publier.py [numéros...]   (sans argument : toutes les fiches)
Une fiche utile à deux matières est copiée dans les deux dossiers."""
import pathlib, shutil, sys
T = pathlib.Path(__file__).resolve().parents[1]; R = T.parent
for ligne in (T/"plan_des_fiches.tsv").read_text(encoding="utf-8").splitlines():
    if ligne.startswith("#") or not ligne.strip(): continue
    source, _, nom, dossiers = ligne.split("\t")
    if sys.argv[1:] and source[:2] not in sys.argv[1:]: continue
    for d in dossiers.split("|"):
        (R/d).mkdir(parents=True, exist_ok=True)
        shutil.copy2(T/"build"/f"{source}.pdf", R/d/nom); print(d + nom)
