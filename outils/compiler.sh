#!/usr/bin/env bash
# Compile les fiches. Usage : outils/compiler.sh [03_fiches_latex/04_xxx.tex ...]   (sans argument : toutes)
# Les PDF sortent dans 03_fiches_latex/build/ ; seule la validation visuelle les fait passer dans output_PDF/.
cd "$(dirname "$0")/../03_fiches_latex" || exit 1
mkdir -p build
if [ $# -eq 0 ]; then set -- [0-9]*.tex; fi
compile() {
  f=$(basename "$1" .tex)
  if latexmk -g -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build "$f.tex" >"build/$f.sortie" 2>&1; then
    ovh=$(grep -c "^Overfull \\\\hbox" "build/$f.log"); ovv=$(grep -c "^Overfull \\\\vbox" "build/$f.log")
    undef=$(grep -ci "undefined" "build/$f.log"); p=$(pdfinfo "build/$f.pdf" | awk '/^Pages/{print $2}')
    echo "OK    $f  pages=$p  hbox_debordantes=$ovh  vbox_debordantes=$ovv  references_non_definies=$undef"
  else echo "ECHEC $f"; grep -m5 -E "^[^ ]+\.(tex|sty):[0-9]+:|^!" "build/$f.log"; return 1; fi
}
export -f compile
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'compile "$1"' _ {}
