# Agent guide to the UBC beamer theme

Reference material for AI agents that write or edit decks with this theme.
Start with `../AGENTS.md`; open the files here when you need the detail.

| File | Read it when |
|------|--------------|
| `components.md` | you need the exact syntax of a slide type, command or environment |
| `recipes.md` | you want a ready-made slide layout to copy |
| `options.md` | you need a theme option, a colour name, a font, or want to restyle something |
| `checklist.md` | you are deciding how much to put on a slide, or a build fails |
| `skills/ubc-beamer-slides/SKILL.md` | your agent supports Agent Skills; it is the same workflow in skill form |

Everything in these files was compiled against the theme. If a file here and
the `.sty` sources in `style/` disagree, the sources win; fix the guide.

Facts used throughout:

- Slide size at `aspectratio=169` is 160 x 90 mm; text width 142 mm.
  At `aspectratio=43` it is 128 x 96 mm; text width 114 mm.
- Base font size is 11 pt (Open Sans under XeLaTeX, Helvetica under pdfLaTeX).
- Below a title with subtitle there is room for 12 lines of body text at 16:9
  (13 at 4:3). Aim for 8 or fewer.
