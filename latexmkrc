# latexmk settings, used by `latexmk` on your computer and by Overleaf.
#
#   latexmk                 builds demo.pdf and template.pdf with XeLaTeX
#   latexmk mytalk.tex      builds one deck
#   latexmk -pdf ...        pdfLaTeX instead (falls back to Helvetica)

# The theme files live in style/. Add that folder to the TeX search path so
# that \usetheme{ubc} finds them.
$ENV{'TEXINPUTS'} = './style//:' . ($ENV{'TEXINPUTS'} // '');

# XeLaTeX by default, so the bundled Open Sans (or an installed Whitney) is
# used. On Overleaf the compiler chosen in the project settings decides.
$pdf_mode = 5;          # 5 = xelatex, 4 = lualatex, 1 = pdflatex
$postscript_mode = $dvi_mode = 0;
@default_files = ('demo.tex', 'template.tex');
$clean_ext = 'nav snm vrb xdv';
