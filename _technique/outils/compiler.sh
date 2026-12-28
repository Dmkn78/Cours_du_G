#!/usr/bin/env bash
# Compile les fiches. Usage : _technique/outils/compiler.sh [numéros...]   ex. : compiler.sh 04 05   (sans argument : toutes)
# Les PDF sortent dans _technique/build/. Après contrôle visuel : _technique/outils/publier.py [numéros...]
T="$(cd "$(dirname "$0")/.." && pwd)"; export T RACINE="$(dirname "$T")"
export TEXINPUTS="$T/gabarit:"
mkdir -p "$T/build"
compile() {
  IFS=$'\t' read -r f dossier _ <<<"$1"
  cd "$RACINE/$dossier" || return 1
  if latexmk -g -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir="$T/build" "$f.tex" >"$T/build/$f.sortie" 2>&1; then
    ovh=$(grep -c "^Overfull \\\\hbox" "$T/build/$f.log"); ovv=$(grep -c "^Overfull \\\\vbox" "$T/build/$f.log")
    undef=$(grep -ci "undefined" "$T/build/$f.log"); p=$(pdfinfo "$T/build/$f.pdf" | awk '/^Pages/{print $2}')
    echo "OK    $f  pages=$p  hbox_debordantes=$ovh  vbox_debordantes=$ovv  references_non_definies=$undef"
  else echo "ECHEC $f"; grep -m5 -E "^[^ ]+\.(tex|sty):[0-9]+:|^!" "$T/build/$f.log"; return 1; fi
}
export -f compile
motif=$( [ $# -eq 0 ] && echo '[0-9][0-9]' || (IFS='|'; echo "$*") )
grep -E "^($motif)_" "$T/plan_des_fiches.tsv" | tr '\n' '\0' | xargs -0 -P 4 -I{} bash -c 'compile "$1"' _ {}
