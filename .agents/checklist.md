# Checklist: fitting content, style, build

## How much fits

Measured at `aspectratio=169`, on a content slide with title and subtitle.
The hard limit is where LaTeX reports an overflow; stay near the target.

| Content | Target | Hard limit |
|---------|--------|------------|
| Lines of body text | 8 | 12 |
| Bullets, one level | 5 to 7 | 12 |
| Words in the slide title | 8 | two lines |
| Words on a standout slide | 12 | about 20 (three lines) |
| Blocks | 2 | 3 |
| Table rows x columns | 6 x 5 | about 8 x 6 at `\small` |
| Lines of code at `\small` (72 characters wide) | 10 | 12 |
| Lines of code at `\footnotesize` (80 characters wide) | 12 | 14 |
| Figure height with title and caption | `0.5\textheight` | `0.55\textheight` |
| Figure height with title, no caption | `0.6\textheight` | `0.65\textheight` |

At `aspectratio=43` the slide is narrower (text width 114 mm instead of
142 mm): lines wrap sooner, so cut text by about a fifth.

When a slide overflows, in this order: cut words, split into two slides, move
detail to the appendix. Reduce the font size only for tables and code.

## Style rules

- The slide title states the point of the slide ("Sparsity improves with
  depth"), not its topic ("Results").
- One idea per slide. A talk has about one content slide per minute.
- Bullets are phrases without a full stop. No more than two levels.
- Use `\alert{}` once per slide at most.
- A figure gets most of the slide; say in the title what it shows.
- Use a standout slide once per section at most, a dark slide occasionally.
- Sentence case in titles, unless the user's own titles use title case.
- Keep the user's wording for their title, names and affiliation exactly.

## Brand rules that an agent can break

These come from the UBC Brand Visual Identity Rules; details in
`../docs/BRAND.md`.

- Do not place, redraw, recolour, stretch, rotate or add effects to a UBC
  logo. Do not use files from `assets/` yourself; the theme places them.
- One UBC mark per slide. Do not add a second one in a figure or footer.
- Do not put text or other graphics directly beside the crest.
- Do not replace the UBC colours with other colours for text or backgrounds.
- Do not bring back the old tagline "a place of mind".
- If the user is a student, mention once that UBC asks students to get
  approval from Brand and Marketing before using the visual identity for
  their own work.

## Build and verify

```sh
sh tools/check_deck.sh deck.tex --png
```

It runs `latexmk -xelatex`, then reports LaTeX errors, slides whose content
is too tall or too wide, missing glyphs and theme warnings, and writes one
PNG per slide to `deck-slides/`. Exit status 0 means clean. Two limits: for
a `[fragile]` frame the reported line number refers to a temporary file, not
to the deck; and a standout slide with too much text is not reported at all.

Without the script: `latexmk deck.tex` in this folder (the `latexmkrc` here
selects XeLaTeX and adds `style/` to the search path), then search `deck.log` for lines starting with `!` and
`Overfull`.

Before reporting a deck as finished:

1. The check script prints `OK`.
2. You have looked at the slide images: nothing touches the footer or the
   crest, no slide is a wall of text, figures are legible.
3. The cover shows the right title, authors and date.
4. The slide count suits the length of the talk.

## Errors and fixes

| Message or symptom | Cause | Fix |
|--------------------|-------|-----|
| `Overfull \vbox (... too high) detected at line N` | The slide ending at line N has too much content | Cut or split; see "How much fits" |
| `Overfull \hbox ... too wide` | Table, formula, verbatim line or long word wider than the text area | `\small`, fewer columns, break the line |
| `File ended while scanning use of \@xverbatim` or `Missing } inserted` near a frame with code | `verbatim` or `\verb` in a frame without `[fragile]` | Add `[fragile]`; keep `\end{frame}` alone on its line |
| Verbatim text contains `\end{frame}` | Beamer stops the frame there | Wrap the frame: `\newenvironment{codeframe}{\begin{frame}[fragile,environment=codeframe]}{\end{frame}}` and use `codeframe` |
| `The font "OpenSans-Regular" cannot be found` | `fonts/` is not next to the deck | Set `fontpath=<path>/fonts/` (and `assetpath`) in `\usetheme` |
| ``File `assets/ubc-crest-blue' not found`` | `assets/` is not next to the deck | Set `assetpath=<path>/assets/` |
| ``File `beamerthemeubc.sty' not found`` | `style/` is not on the TeX search path (bare `xelatex`, or a deck in another folder) | Build with `sh tools/check_deck.sh` or `latexmk` in this folder |
| Outline empty, slide total shows 1 | Only one LaTeX run | Run again, or use `latexmk` |
| Title text on the cover looks small | Automatic shrinking of a long title | Shorten `\title` or move part of it to `\subtitle` |
| Fonts look like Helvetica | Built with pdfLaTeX | Build with XeLaTeX |
| A frame option has no effect after `dark` or `standout` | Typo in the option name | Valid: `dark`, `standout`, `standout=light`, `standout=bright`, `plain`, `fragile`, `t`, `c`, `b`, `label=...`, `noframenumbering`, `allowframebreaks` |

Not supported: `\logo`, `\titlegraphic`, sidebars, and beamer's other
`\usecolortheme` / `\useoutertheme` choices (they would undo the theme).
LuaLaTeX uses the same code as XeLaTeX but has not been tested.
