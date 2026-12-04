---
description: Write an analytical report that answers one question with data, and build it as a PDF in a fixed academic style. Optional argument: the topic, the data, or the folder of the analysis.
allowed-tools: Read, Grep, Glob, Edit, Write, Bash
---

Write an analytical report and build it as a PDF. The report answers one question with data, for example a university data project, a model study, or a technical analysis.

Input: $ARGUMENTS

If the input is empty, use the analysis in the current folder: notebooks, scripts, data, and earlier drafts. If the user names an output format, use it. Otherwise, write the report in LaTeX and build it with XeLaTeX.

Write the report in the language that the user asks for, or else in the language of the request. If the guideline of the course or of the document requires something else, follow the guideline.

## 1. Collect the facts

Get these facts from the user or from the sources. If a fact is missing, ask for it. Do not invent it.

- The main question, in one sentence.
- The data: source, author, period, unit of observation, number of records.
- The method and the reason for it.
- The order of the work, for example the cells of the notebook.
- The previous feedback, if the report follows a proposal or a draft.
- The results, with their numbers.
- For the title page and the running headers: the authors, the course code or the kind of report, the institution, and the date.

Compute each number in the report from the data or take it from the outputs of the analysis. Do not compute a number in your head.

## 2. Follow the skeleton

Use this order. Remove a section or an item that does not apply, for example the feedback table when there is no previous feedback. Rename sections to fit the topic. Start each numbered section on a new page.

1. Title page. Title, a subtitle that names the object, the scope, and the period, then the authors and the date. Then the abstract and the table of contents on the same page.
2. Abstract. One paragraph with what the report studies, the data with its size and source, the variables that the authors built, the method, the main result with its key metric, and whether the robustness checks confirm it. Add one line with the data source.
3. Introduction. Write these parts in order:
   1. The context: what the data records and why it matters.
   2. The data: source, period, and number of records.
   3. The previous feedback and what changed. Add a table with two columns: "Observation" and "Where the report addresses it".
   4. The main question, alone, centered, in bold italics.
   5. The method in one paragraph: its input, its output, and who can use the answer.
   6. The main idea: the answer in one sentence, in bold. The conclusion repeats it word for word.
   7. A map of the report: which sections do what, and the tools used.
4. Data description and cleaning. State what one row is. Give a table of the variables with name, type, and description. Give each quality check as a list item with its consequence, and with its number only if the number changes a decision: missing values, duplicates, inconsistent names. Show the coverage over time and the distribution of the main measure. End with the cleaning decision and its reason.
5. Exploration. One section for each sub-question that leads to the model. If the authors dropped a part of the original question, give a section with the evidence for that choice.
6. Built variables. If a variable does not come in the data, explain how the authors built it. Give the rules in order, how the authors validated it, a summary chart, and its limitation. Put the code in the appendix.
7. Model variables. Change the unit of analysis if the question needs it. Define each variable with a formula and the dimension of the question that it measures. Justify each discarded variable with a number, for example a correlation.
8. Model. Explain why this family of models fits the problem. Give the preprocessing and its reason, how the method works in one paragraph, the criteria for each parameter in a chart with the chosen value highlighted, and a comparison with a second method.
9. Results. Give the rule that names each result, for example a group. Give a profile chart with the defining value highlighted, then one list item for each result with the number that defines it. Report the quality of each result, and name the weakest one. Give concrete examples.
10. Robustness. One subsection for each check. Give the number, what changes, and why. Close the open points from earlier sections here.
11. Conclusion. Answer the question directly, with the main metrics. Say what distinguishes the results. Repeat the main idea. Give a numbered list of limitations and a numbered list of next steps.
12. Appendix: the data tables behind the charts of the body, the code and other material that is not the subject of the report, the theory of each method (the formula, a "Where:" list for the symbols, how to read the value, and the library function that computes it), the design decisions for the charts, questions that an evaluator can ask with short answers, and reproducibility (the files, the order of execution, the random seeds, and the outputs).
13. Bibliography. Include the data source and each method that the report cites, in APA style.

## 3. Apply the clarity rules

Sections:

- Open each section with the question that it answers or its link to the previous section.
- Follow the order in which the work was done, so that the reader can match the report with the code.
- Write a subsection heading as a question when it justifies a choice, for example "Why did we not use the total amount?"
- Refer to other parts by number: "section 9.3", "appendix 1.5". If a section finds a problem that a later section resolves, say so in both places.
- Keep the theory in the appendix. In the body, give the idea in one sentence and the reference to the appendix.

Figures and tables:

- Before each figure or table, say what it shows. If a design choice is not obvious, give the reason, for example why only one element has color.
- After each figure or table, write its reading in this order: the one or two numbers that carry the message, what they mean, the consequence for the next step. Connect the consequence with "so" or "for this reason".
- Write the chart title as a sentence with the conclusion. Write the caption as what the chart measures, with its units.
- In the body, show data as a chart that tells what its data table tells. Put the data table in the appendix, and refer to it below the chart: "The values are in appendix 2.1". Keep in the body only tables of text, such as the variable list or the feedback table.
- Put code, logs, and long listings in the appendix, unless they are the subject of the report. In the body, describe what the code does in one sentence and refer to the appendix.
- Put each figure and table next to the first paragraph that mentions it, never before that paragraph and never inside a paragraph. The reading flow has priority over a full page. Choose the first layout that keeps the float on the same page as its paragraph:
  1. Full width, directly after the paragraph, if it fits in the rest of the page. In LaTeX, use `[H]` of the `float` package.
  2. Beside the paragraph, with the text around it, if the chart stays readable at about half the text width: a bar chart with few bars, a small line chart, a short table. In LaTeX, put `\begin{wrapfigure}{r}{0.45\textwidth}` of the `wrapfig` package directly before the paragraph. The paragraph must be at least as tall as the figure, with no list or heading next to it.
  3. Side by side, if two charts or a chart and a table belong to the same paragraph. Put them in one figure, in two `minipage` blocks of `0.48\textwidth`, with one caption each.
  4. Smaller, if a lower height keeps all labels readable. Export the chart again with the new size. Do not scale the image, because that shrinks its text.
  5. On the next page, directly after the page break, if no other layout fits. Accept the white space, and do not move text around the float.
- Give each entity one name and one color in every table, figure, and paragraph.

Decisions and claims:

- The reading flow has priority. In the body, give only the numbers that answer the question or support a decision. Leave the other numbers in the charts and the appendix tables.
- Give each decision with its reason and the number that supports it.
- Mark decisions and limitations with a bold label at the start of the paragraph: "**Cleaning decision.**", "**Limitation.**".
- Give each number with its unit and its base: "31 of the 38 members", "51% of the 1,980 records".
- Bold the one key fact of a paragraph, at most one per paragraph.
- Interpret each key metric with a published threshold, and cite it. For example, a silhouette between 0.26 and 0.50 indicates a weak structure (Kaufman and Rousseeuw, 1990).
- Report weak results as they are. Name the weak part, give its number, and say which check confirms it.
- If the data does not explain a pattern, say so. Do not invent a cause.

## 4. Apply the visual style

Page and text:

- Letter paper. Body text in a Times-like serif (TeX Gyre Termes), justified. Tables, running headers, footers, and chart text in a Helvetica-like sans (TeX Gyre Heros). Code in a monospace font.
- Header on every page: the course code or the kind of report on the left, the short title in the center, the year on the right, and a thin rule below.
- Footer on every page: the authors on the left, one per line, the page number in the center, the institution on the right, and a thin rule above.
- Title page: the title large and bold, the subtitle in italics between « », the authors, the date, then "Abstract" as a bold centered heading, the abstract in italics, and the table of contents with dot leaders.

Tables:

- Sans text, no vertical lines, a thin grey line between rows.
- Header row with a blue background (`#3C78D8`) and bold white text.
- Highlight only the row or cell that supports the argument, in bold blue text (`#2A78D6`).
- Caption below the table: "Table N: …", translated to the language of the report.

Charts:

- Draw the context in grey (`#BFBFBF`) and only the element that supports the title in one accent color. Use blue (`#257DE0`) by default. Use orange (`#C2410C`) for a risk or a warning topic.
- Put the chart title as a bold sentence at the top left, with a grey subtitle that says what the chart measures.
- Label the data directly. Remove legends, borders, and grids that the reader does not need.
- Use the same sans font in the charts. If the plotting library does not find it by name, load the font file directly, for example with `matplotlib.font_manager.fontManager.addfont`.
- Export each chart as a vector PDF, or as a PNG of at least 200 dpi. Caption below the figure: "Figure N: …", translated.

Use this preamble for a LaTeX report. Change only the values in `\newcommand` and the `babel` language:

```latex
\documentclass[11pt,letterpaper]{article}
\usepackage[margin=2.5cm,headheight=14pt]{geometry}
\usepackage{fontspec}
\setmainfont{TeX Gyre Termes}
\setsansfont{TeX Gyre Heros}
\setmonofont{Latin Modern Mono}
\usepackage[spanish,es-noshorthands,es-tabla]{babel} % es-tabla: "Tabla", not "Cuadro"
\usepackage{amsmath,graphicx,booktabs,colortbl,xcolor,array,enumitem,csquotes,float,wrapfig}
\usepackage{fancyhdr,titlesec,tocloft,etoolbox}
\usepackage[font=small,labelsep=colon]{caption}
\usepackage[hidelinks]{hyperref}

\newcommand{\coursecode}{INF-000}
\newcommand{\shorttitle}{Report title}
\newcommand{\reportyear}{2026}
\newcommand{\authorsfooter}{First Author\\Second Author}
\newcommand{\institution}{University\\Name}

\definecolor{headblue}{HTML}{3C78D8}
\definecolor{hlblue}{HTML}{2A78D6}
\definecolor{rowline}{HTML}{D9D9D9}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\coursecode}
\fancyhead[C]{\small\shorttitle}
\fancyhead[R]{\small\reportyear}
\fancyfoot[L]{\small\sffamily\begin{tabular}[t]{@{}l@{}}\authorsfooter\end{tabular}}
\fancyfoot[C]{\small\sffamily\thepage}
\fancyfoot[R]{\small\sffamily\begin{tabular}[t]{@{}r@{}}\institution\end{tabular}}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0.4pt}
\fancypagestyle{plain}{}

\titleformat{\section}{\Large\bfseries}{\thesection.}{0.6em}{}
\titleformat{\subsection}{\large\bfseries}{\thesubsection}{0.6em}{}
\newcommand{\sectionbreak}{\clearpage}
\renewcommand{\cftsecleader}{\cftdotfill{\cftdotsep}}
\renewcommand{\cftsecfont}{\normalfont}
\renewcommand{\cftsecpagefont}{\normalfont}
\setlength{\cftbeforesecskip}{2pt}
\renewcommand{\cftsecaftersnum}{.}

% Table helpers: \head{} for header cells, \hl{} for the one highlighted value.
\newcommand{\head}[1]{\cellcolor{headblue}\color{white}\bfseries #1}
\newcommand{\hl}[1]{\color{hlblue}\bfseries #1}
\newcommand{\rowrule}{\arrayrulecolor{rowline}\hline\arrayrulecolor{black}}
\AtBeginEnvironment{tabular}{\sffamily\small}

% Main question: centered, bold italics.
\newenvironment{mainquestion}{\begin{center}\bfseries\itshape\large}{\end{center}}
```

Use this title page. Do not use `\maketitle`, because the title page needs the running header and footer:

```latex
\begin{document}
\begin{center}
  {\LARGE\bfseries Report on <object>\par}\vspace{1em}
  {\Large\itshape «<subtitle: focus, scope, and period>»\par}\vspace{1em}
  {\large <Author One> y <Author Two>\par}\vspace{0.5em}
  <date>\par\vspace{1.5em}
  {\bfseries\abstractname\par}
\end{center}
{\small\itshape <abstract paragraph>\par\medskip <data source line>\par}
\tableofcontents
```

The title names the object of the report, for example "Report on External Advisory Services". The subtitle gives the focus, the scope, and the period. `\abstractname` and `\contentsname` take the language of `babel`.

## 5. Build and inspect

1. Build the PDF. For LaTeX, first make sure that the fonts of the preamble exist, for example with `fc-list | grep -i "gyre"`. If a font is missing, use a font of the same kind that exists. Then run `latexmk -xelatex -interaction=nonstopmode <file>.tex`. If the build fails, read the log, fix the first error, and build again.
2. Read the log for overfull boxes and missing references, and fix them.
3. Render each page to an image, for example with `pdftoppm -r 60 -png`, and inspect the images. Look for clipped or overlapping text, tables wider than the margins, empty pages, and a section that does not start on a new page. Make sure that each figure and table comes directly after the paragraph that first mentions it. If a float leaves more than a third of a page empty, try the next layout of section 3. If a figure beside a paragraph overlaps a heading, a list, or the next page, use a full-width layout.
4. Make sure that each number in the text matches the data or the outputs, and that the conclusion repeats the main idea word for word.
5. Report the path of the PDF, the number of pages, and each fact that you left out because it was missing.
