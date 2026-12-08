# Options, colours and fonts

## Theme options

Pass options to `\usetheme[...]{ubc}`. Defaults come first.

| Option | Values | Effect |
|--------|--------|--------|
| `titlestyle` | `light`, `dark`, `bar` | Cover on a pale blue field with a white author strip; on UBC Blue; or pale blue with the UBC publication bar along the bottom |
| `titlelogo` | `crest`, `tab` | On `light` and `dark` covers: crest on a clear background, or the boxed publication tab |
| `sectionpage` | `dark`, `light`, `none` | Divider slide at each `\section` |
| `logo` | `crest`, `none` | Crest in the top right corner of content slides |
| `sectionlabel` | `true`, `false` | Section name above the slide title |
| `progress` | `bar`, `none` | Progress bar on the bottom edge |
| `numbering` | `fraction`, `counter`, `none` | Footer shows `12 / 30`, `12`, or no number |
| `font` | `auto`, `whitney`, `opensans`, `system` | Typeface under XeLaTeX and LuaLaTeX. `auto` uses Whitney if installed, else the bundled Open Sans; `system` uses Arial or Helvetica |
| `math` | `serif`, `sans` | Math font |
| `assetpath` | `assets/` | Folder with the logo files, with trailing slash |
| `fontpath` | `fonts/` | Folder with the bundled fonts, with trailing slash |

`aspectratio=169` or `aspectratio=43` is a class option:
`\documentclass[aspectratio=169]{beamer}`. Add `t` there to top-align all
slides.

Layout options can also be changed after loading, for example between two
parts of a deck: `\ubcset{sectionpage=light}`. `font`, `math`, `assetpath`
and `fontpath` only work in `\usetheme`.

Leave the defaults alone unless the user asks for something else.

## Colours

| Name | HEX | Role | Text colour to use on it |
|------|-----|------|--------------------------|
| `ubcblue` | `#002145` | UBC Blue: body text, dark backgrounds | white, `ubc2975`, `ubc297`, `ubc298` |
| `ubc2935` | `#0055B7` | accent: alerts, bullets, links | white |
| `ubc3005` | `#0077C8` | secondary | white |
| `ubc2995` | `#00A7E1` | accent lines | `ubcblue` |
| `ubc298` | `#40B4E5` | secondary | `ubcblue` |
| `ubc297` | `#6EC4E8` | secondary | `ubcblue` |
| `ubc2975` | `#97D4E9` | light standout background | `ubcblue` |
| `ubcmuted` | tint | secondary text on white (subtitles, captions) | n/a |
| `ubctint` | tint | block panels | `ubcblue`, `ubc2935` |
| `ubcfield` | tint | cover background | `ubcblue`, `ubc2935` |
| `ubcline` | tint | hairlines, grid lines | n/a |
| `ubcaccent` | = `ubc2935` | the accent used by alerts, bullets and the progress bar | n/a |

Rules:

- On white or tinted backgrounds, text is `ubcblue` or `ubc2935` (or
  `ubcmuted` for secondary lines). The lighter blues are too faint for text.
- The lighter blues are for fills, backgrounds, and text on UBC Blue.
- Do not define new colours for text. A faculty or school colour may be used
  as the accent: `\ubcsetaccent{<colour>}` in the preamble.

### Colours for plots

For figures made for the deck (matplotlib, ggplot, pgfplots, TikZ), take the
series colours from the palette in this order and use `#002145` for axes and
labels:

```
#002145  #0055B7  #0077C8  #00A7E1  #40B4E5  #6EC4E8  #97D4E9
```

The first three are dark enough for lines and markers on white. With more
than three series also vary the line style or marker, and label lines
directly instead of using a legend. Use the lighter four for filled areas and
bars. Set the plot font to Open Sans (or Arial) at a size that matches the
slide text, and export as PDF.

## Fonts

| Command | Face (XeLaTeX default) | Used for |
|---------|------------------------|----------|
| default text | Open Sans Regular, Italic, SemiBold | body, titles |
| `\ubclightfamily` | Open Sans Light | large display text (section and standout slides) |
| `\ubcheavyfamily` | Open Sans Bold | rarely needed |
| `\ubcseriffamily` | Merriweather Light | pull quotes |
| `\ttfamily` | Latin Modern Mono | code |

Use them inside a group: `{\ubclightfamily\Large Display text}`.
Sizes: body is `\normalsize` (11 pt). Use `\small` and `\footnotesize` for
dense tables and code, never below `\scriptsize`.

Under pdfLaTeX everything is Helvetica and the light and serif commands fall
back to the regular faces.

## Restyling

The theme uses standard beamer colours and fonts, so the usual commands work
in the preamble:

```latex
\setbeamerfont{frametitle}{size=\fontsize{16}{19}}
\setbeamercolor{framesubtitle}{fg=ubc2935}
```

Theme-specific names: fonts `ubc kicker`, `ubc title label`,
`ubc section number`, `ubc section title`, `ubc standout`, `ubc closing`,
`ubc framenumber`; colours `ubc kicker`, `ubc rule`, `ubc muted`,
`ubc progress`, `ubc framenumber`. Colour changes made with `\setbeamercolor`
apply to light slides; dark and standout slides reset their own set.
