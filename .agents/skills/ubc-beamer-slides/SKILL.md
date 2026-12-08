---
name: ubc-beamer-slides
description: Write or edit a LaTeX beamer presentation with the UBC theme in this repository. Use when asked to make slides, a talk, a deck or a presentation here, or to change slides in an existing .tex deck that loads \usetheme{ubc}.
---

# UBC beamer slides

This repository contains a beamer theme in the University of British Columbia
visual identity. Decks are plain `.tex` files that load `\usetheme{ubc}`.

## Workflow

1. **Collect the content first.** Title in two parts (main part and second
   part), authors, affiliation, venue, length of the talk, and the material:
   paper, notes, figures. Ask for whatever is missing that you cannot infer.
2. **Outline.** Three to five sections, about one content slide per minute.
   Write each slide title as the point the slide makes.
3. **Start from `template.tex`.** Copy it to a new file in the repository
   root so that `assets/` and `fonts/` are found.
4. **Write slides from the recipes.** Choose a layout in
   `.agents/recipes.md`; check syntax in `.agents/components.md`. Use only
   components documented there.
5. **Build and check.** Run `sh tools/check_deck.sh <deck>.tex --png` after each
   batch of slides. Fix everything it reports, then look at the PNGs in
   `<deck>-slides/`.
6. **Report.** Give the path of the PDF, the slide count, and anything you
   had to cut or could not verify.

## Rules that matter most

- At most 7 bullets or 8 lines per slide; 12 lines is the point of overflow.
- Text colours: `ubcblue` or `ubc2935` on white; white or the three lightest
  blues on UBC Blue. No other text colours.
- Never add or alter a UBC logo; never use `\logo` or `\titlegraphic`.
- Frames with `verbatim` or `\verb` need `[fragile]`.
- Compile with XeLaTeX.

## Reference files

- `AGENTS.md`: overview and rules
- `.agents/components.md`: every slide type, command and environment
- `.agents/recipes.md`: copy-paste slide layouts
- `.agents/options.md`: theme options, colours, fonts
- `.agents/checklist.md`: capacity limits, style, build errors and fixes
- `demo.tex`: a worked example of every feature
