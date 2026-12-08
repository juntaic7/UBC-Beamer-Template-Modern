# Recipes

Complete slides to copy and fill in. Each one compiles as it stands inside a
deck that loads `amsmath` and `booktabs`. Replace the placeholder text and the
`figures/...` paths.

Pick by what the slide has to do:

| The slide shows | Recipe |
|-----------------|--------|
| a few points | [Bullets](#bullets) |
| a claim and its evidence | [Text and figure](#text-and-figure) |
| one large figure | [Full-width figure](#full-width-figure) |
| two things to compare | [Comparison](#comparison) |
| results in numbers | [Table with takeaway](#table-with-takeaway) |
| a method or formula | [Formula with explanation](#formula-with-explanation) |
| steps of a pipeline | [Process in steps](#process-in-steps) |
| headline statistics | [Big numbers](#big-numbers) |
| the key message | [Standout](#standout) |
| a quotation | [Quote](#quote) |
| code | [Code listing](#code-listing) |
| a summary | [Takeaways](#takeaways) |

## Bullets

```latex
\begin{frame}{What the slide claims}{Optional context in one line}
  \begin{itemize}
    \item First point, as a short phrase
    \item Second point
    \begin{itemize}
      \item Supporting detail
    \end{itemize}
    \item Third point, with \alert{the part to notice}
  \end{itemize}
\end{frame}
```

## Text and figure

```latex
\begin{frame}{The finding, stated as a sentence}
  \begin{columns}[c,onlytextwidth]
    \begin{column}{0.4\textwidth}
      \begin{itemize}
        \item What to look at
        \item What it shows
        \item Why it matters
      \end{itemize}
    \end{column}
    \begin{column}{0.54\textwidth}
      \centering
      \includegraphics[width=\linewidth,height=0.6\textheight,keepaspectratio]{figures/result.pdf}
    \end{column}
  \end{columns}
\end{frame}
```

## Full-width figure

```latex
\begin{frame}{The finding, stated as a sentence}
  \begin{figure}
    \includegraphics[width=\textwidth,height=0.55\textheight,keepaspectratio]{figures/result.pdf}
    \caption{What the axes are and what the reader should see.}
  \end{figure}
\end{frame}
```

## Comparison

```latex
\begin{frame}{Two approaches}{Where they differ}
  \begin{columns}[T,onlytextwidth]
    \begin{column}{0.47\textwidth}
      \begin{block}{Approach A}
        \begin{itemize}
          \item Strength
          \item Weakness
        \end{itemize}
      \end{block}
    \end{column}
    \begin{column}{0.47\textwidth}
      \begin{alertblock}{Approach B (ours)}
        \begin{itemize}
          \item Strength
          \item Weakness
        \end{itemize}
      \end{alertblock}
    \end{column}
  \end{columns}
\end{frame}
```

## Table with takeaway

```latex
\begin{frame}{The result in one sentence}
  \begin{columns}[c,onlytextwidth]
    \begin{column}{0.56\textwidth}
      \small
      \begin{tabular}{@{}lrrr@{}}
        \toprule
        Model & Params & Accuracy & F1 \\
        \midrule
        Baseline          &  12M & 81.2 & 0.79 \\
        Variant           &  12M & 86.9 & 0.85 \\
        \textbf{Proposed} & \textbf{14M} & \textbf{90.4} & \textbf{0.89} \\
        \bottomrule
      \end{tabular}
    \end{column}
    \begin{column}{0.38\textwidth}
      \ubclabel{Takeaway}
      \begin{itemize}
        \item What the bold row shows
        \item What it costs
      \end{itemize}
    \end{column}
  \end{columns}
\end{frame}
```

## Formula with explanation

```latex
\begin{frame}{The objective}{Reconstruction plus a sparsity penalty}
  \[
    \mathcal{L} \;=\; \underbrace{\lVert \mathbf{x}-\hat{\mathbf{x}}\rVert_2^2}_{\text{reconstruction}}
      \;+\; \lambda\,\underbrace{\lVert \mathbf{z}\rVert_1}_{\text{sparsity}}
  \]
  \begin{block}{Reading it}
    Larger $\lambda$ gives fewer active features and a larger reconstruction error.
  \end{block}
\end{frame}
```

## Process in steps

```latex
\begin{frame}{How the pipeline works}
  \begin{columns}[T,onlytextwidth]
    \begin{column}{0.3\textwidth}
      \ubclabel{Step 1}\par\smallskip
      \textbf{Collect}\par
      {\small One line on what happens here.}
    \end{column}
    \begin{column}{0.3\textwidth}
      \ubclabel{Step 2}\par\smallskip
      \textbf{Train}\par
      {\small One line on what happens here.}
    \end{column}
    \begin{column}{0.3\textwidth}
      \ubclabel{Step 3}\par\smallskip
      \textbf{Evaluate}\par
      {\small One line on what happens here.}
    \end{column}
  \end{columns}
\end{frame}
```

## Big numbers

```latex
\begin{frame}{The result at a glance}
  \begin{columns}[T,onlytextwidth]
    \begin{column}{0.3\textwidth}
      \ubcnumber{12}{datasets evaluated}
    \end{column}
    \begin{column}{0.3\textwidth}
      \ubcnumber{3.4x}{faster than the baseline}
    \end{column}
    \begin{column}{0.3\textwidth}
      \ubcnumber{91\%}{accuracy on the held-out set}
    \end{column}
  \end{columns}
\end{frame}
```

## Standout

```latex
\begin{frame}[standout]
  The one sentence the audience should \alert{remember}.
\end{frame}
```

## Quote

```latex
\begin{frame}{Why this matters}
  \ubcquote[Author Name, Venue 2026]{A short quotation that makes the point
    better than a paraphrase would.}
\end{frame}
```

## Code listing

```latex
\begin{frame}[fragile]{The core of the method}{A few lines of Python}
\small
\begin{verbatim}
def step(x, W_enc, W_dec, b_enc, b_dec, lam):
    z = relu(W_enc @ (x - b_dec) + b_enc)
    x_hat = W_dec @ z + b_dec
    return mse(x, x_hat) + lam * z.abs().sum()
\end{verbatim}
\end{frame}
```

## Takeaways

```latex
\begin{frame}[dark]{Takeaways}
  \begin{enumerate}
    \item The main result, in one line
    \item The second result
    \item What comes next
  \end{enumerate}
\end{frame}
```

## A typical talk

```latex
\maketitle
\begin{frame}{Outline}
  \tableofcontents
\end{frame}
\section{Motivation}
% 2-3 content slides
\section{Method}
% 3-5 content slides, one standout
\section{Results}
% 3-5 content slides
\section{Conclusion}
% one Takeaways slide
\closingframe[your.name@ubc.ca]{Thank you}
\appendix
% backup slides
```
