#!/usr/bin/env bash
# Rend chaque page d'un PDF en PNG. Usage : rendre_pages.sh source.pdf dossier_sortie dpi
set -euo pipefail
mkdir -p "$2"
pdftoppm -r "${3:-110}" -png "$1" "$2/p" 2>/dev/null
ls "$2" | wc -l
