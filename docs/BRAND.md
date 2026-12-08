# Brand notes

How this theme applies the UBC Brand Visual Identity Rules (2024, version 1.4)
and the colour and font page on
[brand.ubc.ca](https://brand.ubc.ca/guidelines/downloads/ubc-colour-and-fonts/).

## Colours

| Name       | Pantone  | HEX       | Text colour that passes WCAG AA on it |
|------------|----------|-----------|----------------------------------------|
| `ubcblue`  | PMS 282  | `#002145` | white, `ubc2975`, `ubc297`, `ubc298`   |
| `ubc2935`  | PMS 2935 | `#0055B7` | white |
| `ubc3005`  | PMS 3005 | `#0077C8` | white |
| `ubc2995`  | PMS 2995 | `#00A7E1` | `ubcblue` |
| `ubc298`   | PMS 298  | `#40B4E5` | `ubcblue` |
| `ubc297`   | PMS 297  | `#6EC4E8` | `ubcblue` |
| `ubc2975`  | PMS 2975 | `#97D4E9` | `ubcblue` |

UBC Blue and white are the primary colours; the six lighter blues are the
secondary palette and are only used together with UBC Blue. On white, text is
set in `ubcblue` or `ubc2935` only. Helper colours `ubcmuted`, `ubctint`,
`ubcfield` and `ubcline` are tints of the palette. Every text and background pair the theme
uses has a contrast ratio of at least 4.5:1.

A faculty or school colour may be added as an accent with `\ubcsetaccent`; it
must not replace the UBC colours.

## Fonts

| Brand font (rules, section 2.4) | In this theme |
|---------------------------------|---------------|
| Whitney (primary)               | Used automatically under XeLaTeX or LuaLaTeX when the Book, Semibold, Light and Bold weights and their italics are installed. Whitney is licensed and cannot be bundled; UBC faculty and unit communicators can get it from Brand and Marketing. |
| Open Sans (free alternative)    | Bundled in `fonts/opensans/`; the default. |
| Guardian Egyptian (secondary)   | Not bundled. Its free alternative Merriweather is in `fonts/merriweather/` and is used for pull quotes. |
| Arial / Helvetica               | `font=system` under XeLaTeX or LuaLaTeX; always under pdfLaTeX. |

The Whitney branch looks fonts up by the names `Whitney Book`,
`Whitney Semibold`, and so on. It has not been tested, because Whitney was not
available when the theme was written. If your copy uses other names, set the
fonts yourself after `\usetheme` with `\setsansfont` and
`\renewfontfamily\ubclightfamily`.

## How the brand rules are applied

| Rule (Visual Identity Rules v1.4) | In the theme |
|-----------------------------------|--------------|
| Logo only in UBC Blue, black or white; never redrawn, distorted or given effects (2.1) | Logo files are the official vector outlines, always scaled proportionally |
| Blue logo on light backgrounds, white logo on dark ones (2.1) | The crest switches automatically with the frame colour |
| Clear space of at least half the crest width around the logo (2.1) | Crest sits 4.8 mm from the top (7 mm on the cover), one margin from the right, and the title is kept clear of it |
| Avoid several UBC marks on one page (2.2) | One mark per frame: crest, tab or bar on the cover, crest on content frames, Full Signature on the closing frame |
| No text or tagline attached to the logo (2.1) | Nothing is set next to the marks; the retired "a place of mind" tagline is gone |
| Primary and secondary colours; secondary only with UBC Blue; AA contrast (2.3) | See Colours |
| Whitney, with Open Sans, Merriweather and Arial as named alternatives (2.4) | See Fonts |
| Publication tab bleeds off the top, sits in a corner, inset from the side (3.5) | `titlelogo=tab` |
| Publication bar at the bottom of the cover, at least 0.625 in high, extended or shortened only on its right side (3.5) | `titlestyle=bar` |
| 16:9 and 4:3 formats (3.6) | `aspectratio=169` or `aspectratio=43` |

Things the theme cannot do for you: do not place a second UBC logo or a unit
signature next to the crest, do not put the crest on a busy photograph, and do
not recolour or stretch any of the files in `assets/`.

## Logo artwork

The files in `assets/` come from the official UBC design packages:

| File | Source |
|------|--------|
| `ubc-bar-{blue,white}.pdf` | UBC Publication Bars design package v1.2 |
| `ubc-tab-{top,bottom}-{blue,white}.pdf` | UBC Publication Tab design package v1.0 |
| `ubc-crest-{blue,white}.pdf` | the crest from the publication tab, without its background box |
| `ubc-signature-{white,blue}.png` | the Full Signature in UBC's PowerPoint template (v1.1) |

The print packages are CMYK. For slides, `tools/build_assets.py` writes the
same outlines again with the official RGB values (`#002145` and white) so the
logo matches the slide background on screen. The shapes are not edited. The
blue signature bitmap is set to `#002145` in the same way. If you have the
official RGB logo files from brand.ubc.ca, you can replace the files in
`assets/` with them under the same names.

To rebuild the assets from the original packages:

```sh
pip install pikepdf pillow numpy          # plus poppler's pdftoppm
python3 tools/build_assets.py <publication-bar-package> <publication-tab-package> <UBC_Text_PPT_16_9_Arial.pptx>
```
