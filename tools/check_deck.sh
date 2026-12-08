#!/bin/sh
# Build a deck that uses the UBC beamer theme and report anything that needs
# fixing: LaTeX errors, slides whose content does not fit, missing glyphs.
#
#   tools/check_deck.sh path/to/deck.tex          build and report
#   tools/check_deck.sh path/to/deck.tex --png    also render every slide to PNG
#
# Exit status: 0 clean, 1 problems found, 2 could not run.
# Needs latexmk and XeLaTeX; --png needs pdftoppm (poppler).
set -u

if [ $# -lt 1 ] || [ ! -f "$1" ]; then
  echo "usage: $0 path/to/deck.tex [--png]" >&2
  exit 2
fi
command -v latexmk >/dev/null 2>&1 || { echo "latexmk not found" >&2; exit 2; }

root=$(cd "$(dirname "$0")/.." && pwd)
dir=$(cd "$(dirname "$1")" && pwd)
base=$(basename "$1" .tex)
png=${2:-}

cd "$dir" || exit 2
# make the theme files in style/ findable from any folder (the trailing colon
# keeps the standard TeX search path)
TEXINPUTS="$root/style:${TEXINPUTS:-}"
export TEXINPUTS

latexmk -xelatex -interaction=nonstopmode -halt-on-error "$base.tex" \
  >"$base.build.txt" 2>&1
built=$?
log="$base.log"
problems=0

if [ ! -f "$log" ]; then
  echo "FAIL  no log file; see $dir/$base.build.txt"
  exit 1
fi

if [ $built -ne 0 ] || grep -q '^!' "$log"; then
  problems=1
  echo "FAIL  LaTeX errors:"
  grep -n -A4 '^!' "$log" | sed 's/^/      /' | head -40
fi

# In beamer an overfull \vbox means a slide has more content than fits.
# "detected at line N" is the line of that slide's \end{frame}.
if grep -q '^Overfull \\vbox' "$log"; then
  problems=1
  echo "FAIL  content too tall for the slide (shorten, split, or use smaller type):"
  grep '^Overfull \\vbox' "$log" | sed 's/^/      /'
fi
if grep -q '^Overfull \\hbox' "$log"; then
  problems=1
  echo "FAIL  content too wide (table, formula, verbatim or long word):"
  grep '^Overfull \\hbox' "$log" | sed 's/^/      /'
fi
if grep -q 'Missing character' "$log"; then
  problems=1
  echo "FAIL  glyphs missing from the font:"
  grep 'Missing character' "$log" | sort -u | sed 's/^/      /' | head -10
fi
if grep -q 'Package beamerthemeubc Warning' "$log"; then
  problems=1
  echo "FAIL  theme warnings (usually a wrong assetpath or fontpath):"
  grep -A2 'Package beamerthemeubc Warning' "$log" | sed 's/^/      /' | head -12
fi

if [ -f "$base.pdf" ] && command -v pdfinfo >/dev/null 2>&1; then
  pages=$(pdfinfo "$base.pdf" 2>/dev/null | awk '/^Pages:/ {print $2}')
  echo "INFO  $dir/$base.pdf: $pages pages"
fi

if [ "$png" = "--png" ] && [ -f "$base.pdf" ]; then
  if command -v pdftoppm >/dev/null 2>&1; then
    mkdir -p "$base-slides"
    pdftoppm -r 60 -png "$base.pdf" "$base-slides/slide"
    echo "INFO  slide images in $dir/$base-slides/ (look at them before you finish)"
  else
    echo "INFO  pdftoppm not found; skipping slide images"
  fi
fi

if [ $problems -eq 0 ]; then
  echo "OK    no errors, nothing overflows"
  rm -f "$base.build.txt"
  exit 0
fi
exit 1
