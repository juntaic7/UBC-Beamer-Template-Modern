# Components

Every building block of a deck: what it is for, its syntax, and its limits.
Code blocks that start with `\begin{frame}` are complete slides.

Contents: [Cover](#cover) · [Section divider](#section-divider) ·
[Content slide](#content-slide) · [Dark slide](#dark-slide) ·
[Standout slide](#standout-slide) · [Plain slide](#plain-slide) ·
[Closing slide](#closing-slide) · [Appendix](#appendix) · [Lists](#lists) ·
[Emphasis](#emphasis) · [Blocks](#blocks) · [Columns](#columns) ·
[Figures](#figures) · [Tables](#tables) · [Math](#math) · [Code](#code) ·
[Pull quote](#pull-quote) · [Big number](#big-number) · [Label](#label) ·
[Outline](#outline) · [Footnotes and references](#footnotes-and-references) ·
[Overlays](#overlays) · [Footer](#footer)

## Cover

The first slide. Set the fields in the preamble, then call `\maketitle` once,
directly after `\begin{document}` and outside any frame.

```latex
\titlelabel{Departmental seminar}       % optional small capitals line
\title{Main Part of the Title}          % large, semibold
\subtitle{Second Part of the Title}     % optional, smaller, under the title
\author{First Author, Second Author}
\institute{Department of Computer Science}
\date{\today}
```

- A paper title "Main: Second" goes in as `\title{Main}` and `\subtitle{Second}`.
  Do not put a colon at the end of `\title`.
- `\title[Short form]{...}` sets the text shown in the footer of later slides.
- Long titles shrink automatically; there is nothing to tune.
- `\titlelabel` is for the venue or kind of talk, a few words at most.
- Separate authors with commas. Leave any field out to drop its line.
- Do not use `\titlegraphic` or `\logo`; they are ignored.
- Style is chosen with the `titlestyle` and `titlelogo` options (`options.md`).

## Section divider

`\section{Name}` inserts a full-slide divider with the section number and
name, and sets the small label above the titles of the slides that follow.

```latex
\section{Results}
```

- Keep section names to a few words; they are shown at 24 pt.
- `\section*{Name}` makes no divider but still sets the label above the
  following slide titles. `\subsection` makes no divider either; it only
  appears in the outline.
- Three to five sections suit most talks.
- Turn dividers off with the option `sectionpage=none`.

## Content slide

The standard slide: white, title in UBC Blue, crest top right, footer.

```latex
\begin{frame}{Slide title}{Optional slide subtitle}
  Body text.
\end{frame}
```

- The title is one line if possible, two at most. The subtitle is one line.
- Content is centred vertically. Add `[t]` to start it at the top:
  `\begin{frame}[t]{Title}`.
- A slide without a title is allowed but should be rare.

## Dark slide

A content slide on UBC Blue with white text. Lists, blocks, alerts, links and
the crest switch colour automatically.

```latex
\begin{frame}[dark]{Slide title}{Optional subtitle}
  \begin{itemize}
    \item White text on UBC Blue
    \item \alert{Alerts} turn light blue
  \end{itemize}
\end{frame}
```

- Use sparingly, for a change of pace or for images with dark backgrounds.
- On a dark slide use only white, `ubc2975`, `ubc297` or `ubc298` for text.

## Standout slide

One sentence, large, on a full colour background, without footer. For the key
message of a section.

```latex
\begin{frame}[standout]
  The one sentence the audience should remember from this section.
\end{frame}
```

- Variants: `[standout]` UBC Blue, `[standout=light]` pale blue (PMS 2975),
  `[standout=bright]` bright blue (PMS 2935).
- At most about 20 words, which is three lines. No title, no lists, no
  figures. Longer text is not reported as an overflow, so look at the slide.
- `\alert{...}` highlights a few words.

## Plain slide

An empty slide without crest or footer, for a figure that needs the full area.

```latex
\begin{frame}[plain]
  \centering
  \includegraphics[width=\textwidth,height=0.9\textheight,keepaspectratio]{figures/overview.pdf}
\end{frame}
```

## Closing slide

The last slide of the talk: UBC Blue with the UBC Full Signature.
Call it outside any frame.

```latex
\closingframe[your.name@ubc.ca\\github.com/yourname]{Thank you}
```

- The mandatory argument is the large line ("Thank you", "Questions?").
- The optional argument is small print; separate lines with `\\`.
- No overlays (`\pause`) and no verbatim inside it.

## Appendix

Backup slides after the closing slide.

```latex
\appendix
\begin{frame}{Additional results}
  Extra material.
\end{frame}
```

- Slides after `\appendix` are numbered A1, A2, ... and do not count towards
  the total or the progress bar.
- Do not start a `\section` after `\appendix` unless you want another divider.

## Lists

```latex
\begin{frame}{Lists}
  \begin{itemize}
    \item First level
    \begin{itemize}
      \item Second level
    \end{itemize}
    \item First level again
  \end{itemize}
  \begin{enumerate}
    \item Step one
    \item Step two
  \end{enumerate}
\end{frame}
```

- Three levels exist; use two at most.
- `description` works too: `\item[Term] explanation`.
- At most 7 items on a slide. Items are phrases, not paragraphs.

## Emphasis

| Markup | Result | Use for |
|--------|--------|---------|
| `\alert{text}` | bold, accent blue | the one thing to notice on the slide |
| `\textbf{text}` | semibold | key terms |
| `\emph{text}` | italic | titles, variables in prose |
| `\structure{text}` | bold, accent blue | rarely needed |
| `\texttt{text}` | monospace | code, file names |

Do not colour text by hand with `\textcolor` except with `ubcblue` or
`ubc2935` on white slides.

## Blocks

Tinted panels with a colour stripe on the left.

```latex
\begin{frame}{Blocks}
  \begin{block}{Definition}
    For set-up, definitions and anything worth framing.
  \end{block}
  \begin{alertblock}{Caveat}
    For the result or warning to remember.
  \end{alertblock}
  \begin{exampleblock}{Example}
    For worked examples and side notes.
  \end{exampleblock}
\end{frame}
```

- An empty title, `\begin{block}{}`, gives a panel without heading.
- `theorem`, `definition`, `lemma`, `corollary`, `proof` and `example` use the
  same look.
- Blocks take the width of their container; put them in columns to place them
  side by side. Do not nest blocks.
- Two or three blocks per slide at most.

## Columns

```latex
\begin{frame}{Two columns}
  \begin{columns}[T,onlytextwidth]
    \begin{column}{0.47\textwidth}
      Left.
    \end{column}
    \begin{column}{0.47\textwidth}
      Right.
    \end{column}
  \end{columns}
\end{frame}
```

- Always pass `onlytextwidth`. `[T]` aligns tops, `[c]` centres.
- Widths should add up to about `0.94\textwidth` so a gutter remains:
  `0.47 + 0.47`, `0.58 + 0.36`, or `0.3 + 0.3 + 0.3`.

## Figures

```latex
\begin{frame}{A figure}
  \begin{figure}
    \includegraphics[width=0.8\textwidth,height=0.55\textheight,keepaspectratio]{figures/result.pdf}
    \caption{One sentence saying what the figure shows.}
  \end{figure}
\end{frame}
```

- Always give both `width` and `height` with `keepaspectratio` so the image
  cannot push content off the slide. With a title and a caption, keep
  `height` at `0.55\textheight` or less; without a caption `0.65\textheight`.
- Captions are numbered ("Figure 1") and set small. Leave `\caption` out when
  the slide title already says it.
- Prefer vector PDFs. For plots made for the deck use the palette
  (`options.md`, "Colours for plots").

## Tables

```latex
\begin{frame}{A table}
  \begin{table}
    \small
    \begin{tabular}{@{}lrr@{}}
      \toprule
      Model & Accuracy & F1 \\
      \midrule
      Baseline & 81.2 & 0.79 \\
      \textbf{Ours} & \textbf{90.4} & \textbf{0.89} \\
      \bottomrule
    \end{tabular}
    \caption{Placeholder results.}
  \end{table}
\end{frame}
```

- Needs `\usepackage{booktabs}`. No vertical rules.
- At most about 6 columns and 8 rows. Use `\small` or `\footnotesize` for
  wide tables, and bold the row you want read.

## Math

Serif math is the default and sits well with the sans serif text.

```latex
\begin{frame}{Math}
  The loss is
  \[
    \mathcal{L} = \lVert \mathbf{x}-\hat{\mathbf{x}}\rVert_2^2 + \lambda \lVert \mathbf{z}\rVert_1 .
  \]
\end{frame}
```

- Load `amsmath` for `align`, `\text`, `\operatorname`.
- One or two displayed formulas per slide.

## Code

```latex
\begin{frame}[fragile]{Code}
\begin{verbatim}
def encode(x):
    return relu(W @ (x - b_dec) + b_enc)
\end{verbatim}
\end{frame}
```

- `[fragile]` is required for `verbatim`, `\verb` and `lstlisting`.
- In a fragile frame `\end{frame}` must stand alone at the start of a line.
- Put `\small` or `\footnotesize` before the block for longer listings.
  Below a title with subtitle, `\small` holds 12 lines of up to 72
  characters and `\footnotesize` 14 lines of up to 80 characters.
- Fragile frames cannot be the argument of another command.

## Pull quote

A quotation in the serif accent face with a small source line.

```latex
\begin{frame}{A quote}
  \ubcquote[Author, year]{The one sentence worth quoting in full.}
\end{frame}
```

- The optional argument is the source; it is set in small capitals.
- One quote per slide, three lines at most.

## Big number

A large figure with a short caption, for headline statistics.

```latex
\begin{frame}{Headline numbers}
  \begin{columns}[T,onlytextwidth]
    \begin{column}{0.3\textwidth} \ubcnumber{12}{datasets} \end{column}
    \begin{column}{0.3\textwidth} \ubcnumber{3.4x}{faster than the baseline} \end{column}
    \begin{column}{0.3\textwidth} \ubcnumber{91\%}{accuracy} \end{column}
  \end{columns}
\end{frame}
```

- The number is short: up to about 5 characters. The caption is a few words.

## Label

`\ubclabel{Text}` sets a small letterspaced capitals label, the same style as
the section name above slide titles. Use it as a heading above a list or a
column: `\ubclabel{Chart colours}`.

## Outline

```latex
\begin{frame}{Outline}
  \tableofcontents
\end{frame}
```

Place it after `\maketitle`. It lists sections with their numbers; needs two
LaTeX runs (`latexmk` and the check script handle that).

## Footnotes and references

`\footnote{text}` works on content slides and inside columns. For a reference
list:

```latex
\begin{frame}{References}
  \begin{thebibliography}{9}
    \bibitem{key} A. Author.
      \newblock Title of the paper.
      \newblock \emph{Venue}, 2026.
  \end{thebibliography}
\end{frame}
```

`\cite`, `biblatex` and `\url{...}` work as usual; links are coloured
automatically.

## Overlays

Standard beamer overlays work: `\pause`, `\item<2->`, `\only<2>{...}`,
`\uncover<3->{...}`. The slide number and progress bar count frames, not
overlay steps. Use them only when revealing step by step helps the audience.

## Footer

Each content slide shows the (short) title on the left, the slide number on
the right and a progress bar along the bottom edge. Control them with the
`numbering` and `progress` options; shorten the text with `\title[Short]{...}`.
