# AGENTS.md

Instructions for AI agents working in this repository. It holds a LaTeX beamer
theme in the visual identity of the University of British Columbia (UBC), and
decks are written by copying `template.tex`.

## Writing a deck

1. Copy `template.tex` to a new `.tex` file in this folder and edit it.
2. Use only the components listed in `.agents/components.md`; copy slide
   layouts from `.agents/recipes.md`.
3. Build and check after every batch of slides:

   ```sh
   sh tools/check_deck.sh mytalk.tex          # errors, slides that overflow
   sh tools/check_deck.sh mytalk.tex --png    # also writes mytalk-slides/*.png
   ```

   The script must end with `OK`. Look at the PNGs before you report the deck
   as done; a slide can compile and still look crowded.

Minimal deck:

```latex
\documentclass[aspectratio=169]{beamer}
\usetheme{ubc}
\titlelabel{Departmental seminar}      % optional
\title{Main Part of the Title}
\subtitle{Second Part of the Title}
\author{Name}
\institute{Department}
\begin{document}
\maketitle
\section{Background}                    % makes a divider slide
\begin{frame}{Slide title}{Slide subtitle}
  Content.
\end{frame}
\closingframe{Thank you}
\end{document}
```

## Where to look

| Need | File |
|------|------|
| Every slide type, command and environment, with syntax and limits | `.agents/components.md` |
| Copy-paste slide layouts (columns, figure, table, math, code, quote) | `.agents/recipes.md` |
| Theme options, colours, fonts, customisation | `.agents/options.md` |
| How much fits on a slide, style rules, build errors and fixes | `.agents/checklist.md` |
| A worked example of everything | `demo.tex` (output: `demo.pdf`) |

## Rules

- One idea per slide. At most 7 bullets or 8 lines of text; the hard limit
  before a 16:9 slide overflows is 12 lines. A standout slide holds about 20
  words.
- Every content slide has a title. Give it a subtitle when a second line helps.
- Colour: use the palette names (`ubcblue`, `ubc2935`, ...). Text on white is
  `ubcblue` or `ubc2935` only. Do not introduce other colours for text.
- Logo: never add, move, recolour or resize a UBC logo, and never use `\logo`
  or `\titlegraphic`. The theme places exactly one UBC mark per slide.
- Do not edit `assets/` or `fonts/`.
- Compile with XeLaTeX through `latexmk` or the check script. A bare
  `xelatex deck.tex` does not find the theme in `style/`.
- A frame that contains `verbatim`, `\verb` or `lstlisting` needs `[fragile]`.

## Decks in another folder

The theme files are in `style/`; `latexmkrc` and the check script put that
folder on the TeX search path, so `\usetheme{ubc}` works for decks in this
folder. The theme looks for `assets/` and `fonts/` next to the deck. For a
deck elsewhere, give both paths (with a trailing slash) and build with the
check script, which adds `style/` to `TEXINPUTS`:

```latex
\usetheme[assetpath=../../assets/, fontpath=../../fonts/]{ubc}
```

## Changing the theme itself

| File | Holds |
|------|-------|
| `style/beamerthemeubc.sty` | options; loads the four files below |
| `style/beamercolorthemeubc.sty` | palette, light / dark / standout colour sets |
| `style/beamerfontthemeubc.sty` | font selection and all font sizes |
| `style/beamerinnerthemeubc.sty` | lists, blocks, captions, `\ubcquote`, `\ubcnumber`, `\ubclabel` |
| `style/beamerouterthemeubc.sty` | frame title, footer, logo placement, cover, section, standout and closing slides |

After any change run `sh tools/check_deck.sh demo.tex --png` and
`sh tools/check_deck.sh template.tex`, inspect the images, and keep `README.md`
and the files in `.agents/` in step with the change. `docs/BRAND.md` records
how the UBC brand rules are applied; do not break those.
