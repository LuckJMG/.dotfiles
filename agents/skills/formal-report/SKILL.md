---
name: formal-report
description: Write a formal report and build it as a PDF in a fixed academic style, with a title page, abstract, numbered sections, appendices, and bibliography. Use when the user asks for a report, a technical report, a project or internship report, a lab report, a progress report, or a case study, or asks to turn notes, results, or a draft into a finished PDF document, also when the user only says "write the report" or "arma el informe". Covers the structure, figures, tables, and code placement, the LaTeX template, and the build check. Do not use it for slides, essays without sections, or step-by-step documentation.
---

# Formal report

A formal report answers one main question for a reader who did not do the work, for example a teacher, a client, or a manager. It follows the order of the work, so that the reader can check each step.

If the user names an output format, use it. Otherwise, write the report in LaTeX and build it with XeLaTeX. Write the report in the language that the user asks for, or else in the language of the request. If a guideline of the course or of the organization requires something else, follow the guideline.

## 1. Collect the facts

Get these facts from the user or from the sources: notes, files, code, earlier drafts. If a fact is missing, ask for it. If you cannot ask, leave it out and list it in the final reply. Do not invent it.

- The main question, in one sentence.
- The material: what the report studies, its source, and its scope or period.
- The method or approach, and the reason for it.
- The order of the work.
- The previous feedback, if the report follows a proposal or a draft.
- The results, with their numbers.
- For the title page and the running headers: the authors, the course code or the kind of report, the institution, and the date. If one is missing, write a visible placeholder in brackets, such as "[Author]", and list it in the final reply.

Take each number from the sources or compute it in code. Do not compute a number in your head.

## 2. Follow the skeleton

Use this order. Remove a section or an item that does not apply, for example the feedback table when there is no previous feedback. Rename sections to fit the topic. Start each numbered section on a new page. If most sections are shorter than half a page, delete the `\sectionbreak` line of the template, because many half-empty pages break the reading flow.

1. Title page. Title, a subtitle that names the object, the scope, and the period, then the authors and the date. Then the abstract and the table of contents on the same page.
2. Abstract. One paragraph with what the report studies, the material with its size and source, the method, the main result with its key number, and whether the checks confirm it. Add one line with the source.
3. Introduction. Write these parts in order:
   1. The context: what the report studies and why it matters.
   2. The material: source, scope, and size.
   3. The previous feedback and what changed. Add a table with two columns: "Observation" and "Where the report addresses it".
   4. The main question, alone, centered, in bold italics.
   5. The method in one paragraph: its input, its output, and who can use the answer.
   6. The main idea: the answer in one sentence, in bold. The conclusion repeats it word for word.
   7. A map of the report: which sections do what, and the tools used.
4. Body. One section for each step of the work or each sub-question, in the order of the work. If the authors dropped a part of the original question, give a section with the evidence for that choice.
5. Conclusion. Answer the question directly, with the main numbers. Repeat the main idea. Give a numbered list of limitations and a numbered list of next steps.
6. Appendix: the data tables behind the charts of the body, code and other material that is not the subject of the report, the theory of each method, questions that an evaluator can ask with short answers, and how to reproduce the work, if it applies.
7. Bibliography. Include each source that the report cites, in APA style.

## 3. Apply the clarity rules

Sections:

- Open each section with the question that it answers or its link to the previous section.
- Write a subsection heading as a question when it justifies a choice, for example "Why did we not use the total amount?"
- Refer to other parts by number: "section 9.3", "appendix 1.5". If a section finds a problem that a later section resolves, say so in both places.
- Keep the theory in the appendix. In the body, give the idea in one sentence and the reference to the appendix.

Decisions and claims:

- The reading flow has priority. In the body, give only the numbers that answer the question or support a decision. Leave the other numbers in the charts and the appendix tables.
- Give each decision with its reason and the fact or number that supports it.
- Mark decisions and limitations with a bold label at the start of the paragraph: "**Decision.**", "**Limitation.**".
- Give each number with its unit and its base: "31 of the 38 members", "51% of the 1,980 records".
- Bold the one key fact of a paragraph, at most one per paragraph.
- Report weak results as they are. Name the weak part and give its number.
- If the sources do not explain a fact, say so. Do not invent a cause.

## 4. Place figures, tables, and code

Content:

- If the data has only two or three values, give them in a sentence. Do not make a chart or a table.
- In the body, show data as a chart that tells what its data table tells. Put the data table in the appendix, and refer to it below the chart: "The values are in appendix 2.1". Keep in the body only tables of text, such as a list of terms or the feedback table.
- Put code, logs, and long listings in the appendix, unless they are the subject of the report. In the body, describe what the code does in one sentence and refer to the appendix.
- Before each figure or table, say what it shows. If a design choice is not obvious, give the reason, for example why only one element has color.
- After each figure or table, write its reading in this order: the one or two numbers that carry the message, what they mean, the consequence for the next step. Connect the consequence with "so" or "for this reason".
- Write the chart title as a sentence with the conclusion. Write the caption as what the chart measures, with its units.
- Give each entity one name and one color in every table, figure, and paragraph.

Placement: put each figure and table next to the first paragraph that mentions it, never before that paragraph and never inside a paragraph. The reading flow has priority over a full page. Choose the first layout that keeps the float on the same page as its paragraph:

1. Full width, directly after the paragraph, if it fits in the rest of the page. In LaTeX, use `[H]` of the `float` package.
2. Beside the paragraph, with the text around it, if the chart stays readable at about half the text width: a bar chart with few bars, a small line chart, a short table. In LaTeX, put `\begin{wrapfigure}{r}{0.45\textwidth}` of the `wrapfig` package directly before the paragraph. The paragraph must be at least as tall as the figure, with no list or heading next to it.
3. Side by side, if two charts or a chart and a table belong to the same paragraph. Put them in one figure, in two `minipage` blocks of `0.48\textwidth`, with one caption each.
4. Smaller, if a lower height keeps all labels readable. Export the chart again with the new size. Do not scale the image, because that shrinks its text.
5. On the next page, directly after the page break, if no other layout fits. Accept the white space, and do not move text around the float.

## 5. Apply the visual style

Page and text:

- Letter paper. Body text in a Times-like serif (TeX Gyre Termes), justified. Tables, running headers, footers, and chart text in a Helvetica-like sans (TeX Gyre Heros). Code in a monospace font.
- Header on every page: the course code or the kind of report on the left, the short title in the center, the year on the right, and a thin rule below.
- Footer on every page: the authors on the left, one per line, the page number in the center, the institution on the right, and a thin rule above.
- Title page: the title large and bold, the subtitle in italics between « », the authors, the date, then the word "Abstract" in the language of the report as a bold centered heading, the abstract in italics, and the table of contents with dot leaders. The title names the object of the report, for example "Report on External Advisory Services".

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

For a LaTeX report, copy `assets/template.tex`. It has the preamble, the title page, and the start of the introduction. In the preamble, change only the values in `\newcommand` and the `babel` language. Do not use `\maketitle`, because the title page needs the running header and footer. Use `\head{}` for header cells, `\hl{}` for the one highlighted value, `\rowrule` between rows, and the `mainquestion` environment for the main question.

## 6. Build and inspect

1. Build the PDF. For LaTeX, first make sure that the fonts of the preamble exist, for example with `fc-list | grep -i "gyre"`. If a font is missing, use a font of the same kind that exists. Then run `latexmk -xelatex -interaction=nonstopmode <file>.tex`. If the build fails, read the log, fix the first error, and build again.
2. Read the log for overfull boxes and missing references, and fix them.
3. Render each page to an image, for example with `pdftoppm -r 60 -png`, and inspect the images. Look for clipped or overlapping text, tables wider than the margins, empty pages, and a section that does not start on a new page. Make sure that each figure and table comes directly after the paragraph that first mentions it. If a float leaves more than a third of a page empty, try the next layout of section 4. If a figure beside a paragraph overlaps a heading, a list, or the next page, use a full-width layout.
4. Make sure that each number in the text matches the sources, and that the conclusion repeats the main idea word for word.
5. Report the path of the PDF, the number of pages, and each fact that you left out because it was missing.

## Gotchas

- `babel` with `spanish` names tables "Cuadro" unless the option `es-tabla` is set. The template sets it.
- A `wrapfigure` next to a page break, a list, or a section heading overlaps the text or leaves a hole. Check each one in the rendered pages.
