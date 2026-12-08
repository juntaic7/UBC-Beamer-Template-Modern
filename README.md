# UBC Theme Beamer Template (Agent-Ready)

[![Built by Claude](https://img.shields.io/badge/Built_by-Claude-D97757?logo=claude&logoColor=white)](https://claude.ai)
[![LaTeX beamer](https://img.shields.io/badge/LaTeX-beamer-002145?logo=latex&logoColor=white)](demo.pdf)
[![Engines: XeLaTeX and pdfLaTeX](https://img.shields.io/badge/engine-XeLaTeX_%7C_pdfLaTeX-0055B7)](#quick-start)
[![Agent ready: AGENTS.md](https://img.shields.io/badge/agents-AGENTS.md-0077C8)](AGENTS.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-002145)](LICENSE)

A clean LaTeX beamer theme in the visual identity of the University of British
Columbia: official colours, logo artwork and font choices, bundled in one
self-contained folder.

![Sample frames](docs/preview.png)

> Unofficial template, not produced or endorsed by UBC. The UBC brand rules
> ask students to get approval from UBC Brand and Marketing before using the
> visual identity for their own work.

## Quick start

```latex
\documentclass[aspectratio=169]{beamer}
\usetheme{ubc}

\titlelabel{Departmental seminar}          % optional line above the title
\title{Main Part of the Title}
\subtitle{Second Part of the Title}
\author{Your Name}
\institute{Department or unit}

\begin{document}
\maketitle

\section{Background}                       % adds a divider slide
\begin{frame}{Slide title}{Slide subtitle}
  Hello, UBC.
\end{frame}

\closingframe[your.name@ubc.ca]{Thank you}
\end{document}
```

Copy `template.tex`, keep it in this folder next to `style/`, `assets/`,
`fonts/` and `latexmkrc`, and build with `latexmk template`. `demo.pdf` shows
everything.

The theme files live in `style/`; `latexmkrc` adds that folder to the TeX
search path. To compile without latexmk, set the path yourself:
`TEXINPUTS=./style//: xelatex template` (run it twice).

> ⚠️ **We recommend XeLaTeX as the compiler.** pdfLaTeX also works, but it
> sets the text in Helvetica instead of the bundled Open Sans. On Overleaf the
> default is pdfLaTeX: upload the whole folder, including `latexmkrc`, and
> switch the project's compiler to XeLaTeX in the project settings.

## Options

`\usetheme[option=value, ...]{ubc}`; defaults come first.

| Option         | Values                                  | Effect |
|----------------|-----------------------------------------|--------|
| `titlestyle`   | `light`, `dark`, `bar`                  | Pale blue cover, UBC Blue cover, or cover with the publication bar |
| `titlelogo`    | `crest`, `tab`                          | Clear crest or boxed publication tab on the cover |
| `sectionpage`  | `dark`, `light`, `none`                 | Divider slide at every `\section` |
| `logo`         | `crest`, `none`                         | Crest in the top right corner of slides |
| `sectionlabel` | `true`, `false`                         | Section name above the slide title |
| `progress`     | `bar`, `none`                           | Progress bar along the bottom edge |
| `numbering`    | `fraction`, `counter`, `none`           | Slide number in the footer |
| `font`         | `auto`, `whitney`, `opensans`, `system` | Typeface (XeLaTeX, LuaLaTeX) |
| `math`         | `serif`, `sans`                         | Math font |
| `assetpath`, `fontpath` | `assets/`, `fonts/`            | Where the logo and font files are |

![Cover styles: light, dark, bar](docs/title-styles.png)

## Slides and commands

| What                  | How |
|-----------------------|-----|
| Dark slide            | `\begin{frame}[dark]{Title}` |
| Standout slide        | `\begin{frame}[standout]`, also `standout=light` and `standout=bright` |
| Closing slide         | `\closingframe[small print]{Thank you}` |
| Backup slides         | `\appendix` (numbered A1, A2, ...) |
| Empty slide           | `\begin{frame}[plain]` |
| Pull quote            | `\ubcquote[Source]{Text}` |
| Big number            | `\ubcnumber{42}{caption}` |
| Small label           | `\ubclabel{Label}` |
| Accent colour         | `\ubcsetaccent{<colour>}` |

Colours are available as `ubcblue`, `ubc2935`, `ubc3005`, `ubc2995`, `ubc298`,
`ubc297` and `ubc2975`.

## Fonts

Whitney, UBC's primary font, is licensed and not included; it is used
automatically under XeLaTeX when installed (untested). Otherwise the theme uses
the bundled Open Sans, the free alternative named in the brand rules, with
Merriweather for pull quotes.

## Working with AI agents

[AGENTS.md](AGENTS.md) and the [.agents/](.agents/) folder tell coding agents
how to write decks with this theme: every component with its syntax and
limits, copy-paste slide layouts, options and colours, and a checklist.
`sh tools/check_deck.sh deck.tex --png` builds a deck, reports errors and
slides that overflow, and renders each slide to an image.

## More

[docs/BRAND.md](docs/BRAND.md) lists the palette, how each brand rule is
applied, and where the logo files come from.

## Licence

The theme code is released under the [MIT License](LICENSE). Two parts of the
repository are not covered by it:

- `fonts/`: Open Sans and Merriweather, SIL Open Font License 1.1 (see the
  `OFL.txt` files).
- `assets/`: the UBC logo artwork is a trademark of The University of British
  Columbia. Use it only under UBC's Visual Identity Policy and do not alter it.
