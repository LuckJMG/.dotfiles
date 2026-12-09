---
name: report-writing
description: Write a report that a reader who did not do the work understands on the first read, and build it as a PDF. Use when the user asks for a report, a technical report, a project or internship report, a lab report, a progress report, or a case study, or asks to turn notes, results, or a draft into a finished document, also when the user only says "write the report", "arma el informe", or "make this easier to read". Puts understanding, reading flow, and text quality before formality. Covers the structure, the explanation of each idea, the numbers, figures, tables, and code placement, the LaTeX template, and the build check. Do not use it for slides, essays without sections, or step-by-step documentation.
---

# Report writing

A report explains one main question and its answer to a reader who did not do the work, for example a teacher, a client, or a manager. The goal is that this reader understands the report on the first read, without the code, the data, or the authors next to them.

Apply this order of priority to each choice:

1. Understanding: the reader can explain the answer and why it holds.
2. Reading flow: each paragraph follows from the previous one, and nothing stops the reader.
3. Text quality: clear, exact, and short sentences, with each fact said once.
4. Format: the skeleton, the visual style, and the conventions of a formal document.

If a format rule makes the text harder to understand or to read, drop the format rule. Keep it only if a guideline of the course or the organization requires it.

If the user names an output format, use it. Otherwise, write the report in LaTeX and build it with XeLaTeX. Write the report in the language that the user asks for, or else in the language of the request.

## 1. Collect the facts

Get these facts from the user or from the sources: notes, files, code, earlier drafts. If a fact is missing, ask for it. If you cannot ask, leave it out and list it in the final reply. Do not invent it.

- The main question, in one sentence.
- The reader: who reads the report and what they already know.
- The material: what the report studies, its source, and its scope or period.
- The method or approach, and the reason for it.
- The order of the work.
- The previous feedback, if the report follows a proposal or a draft.
- The results, with their numbers.
- For the title page: the authors, the course code or the kind of report, the institution, and the date. If one is missing, write a visible placeholder in brackets, such as "[Author]", and list it in the final reply.

Take each number from the sources or compute it in code. Do not compute a number in your head.

## 2. Build the line of argument

Before you write, write the argument as five to ten sentences: the question, each step that the reader needs to reach the answer, and the answer. Each sentence must follow from the one before it. The sections of the report expand these sentences, in this order.

If a step does not lead to the answer, leave it out of the body. Put it in the appendix if the reader can need it to check the work. Follow the order of the work only where it is also the order of understanding.

## 3. Follow the skeleton

Remove a section or an item that does not apply, for example the feedback table when there is no previous feedback. Rename sections to fit the topic. Do not start each section on a new page, because half-empty pages break the reading flow.

1. Title page. Title, a subtitle that names the object, the scope, and the period, then the authors and the date. Then the abstract and the table of contents on the same page.
2. Abstract. One paragraph with what the report studies, the material, the method, the answer, and how sure the answer is. A reader who reads only the abstract must know the answer.
3. Introduction:
   1. The context: what the report studies and why the reader needs the answer.
   2. The main question, alone, centered, in bold italics.
   3. The answer in one sentence, in bold, so that the reader reads the rest with the answer in mind.
   4. The previous feedback and what changed, if there is a draft. Add a table with two columns: "Observation" and "Where the report addresses it".
   5. A map of the report, in one or two sentences, only if the report has more than five sections.
4. Body. One section for each sentence of the line of argument.
5. Conclusion. Answer the question with the main numbers, in new words, not a copy of the introduction. Say what the reader can do with the answer. If the sources give no actions, derive them only from the results, and say that they are proposals. Give the limitations and the next steps that change how the reader can use the answer.
6. Appendix: the data tables behind the charts of the body, code and other material that is not the subject of the report, the theory of each method, and how to reproduce the work, if it applies.
7. Bibliography. Include each source that the report cites, in APA style. If the report cites no source, leave the bibliography out.

## 4. Write for understanding

Paragraphs:

- Give each paragraph one idea. Put the idea in the first sentence, and use the other sentences to explain or support it.
- Link each paragraph to the previous one. The first sentence says why this idea comes next: a consequence, a contrast, a question that the previous paragraph opened.
- Open each section with its link to the previous section. Open with a question only where it helps, because the same opening in every section reads like a form.
- Write reasoning as prose. Use a list only for three or more parallel items that the reader can read in any order, such as limitations. A list breaks a chain of reasons into pieces that the reader must join.

Ideas and terms:

- Define each technical term at its first use, in plain words, with an example from the report: "silhouette (how much closer each point is to its own group than to the next group)".
- Use one name for each thing in the whole report. A new name makes the reader think that it is a new thing.
- Explain each method by what it does with the material of the report, not in general. Give the idea in one or two sentences in the body. Put the formulas and the theory in the appendix, with a reference.
- Give a concrete example for each abstract claim, such as one record, one case, or one group.
- Give each decision with its reason and the fact or number that supports it, in the same sentence or the next.
- Report weak results as they are. Name the weak part and give its number. If the sources do not explain a fact, say so. Do not invent a cause.

Numbers:

- In the body, give only the numbers that answer the question or support a decision. Leave the other numbers in the charts and the appendix tables.
- Give each number with its unit and its base: "31 of the 38 members", "51% of the 1,980 records".
- Round a number to the digits that the reader needs. Write "about a third", not "33.42%", if the exact value does not change the conclusion.

Emphasis:

- Bold at most one key fact in a paragraph, and only where the reader can miss it.
- Refer to other parts by number: "section 3.2", "appendix 1.5". If a section finds a problem that a later section resolves, say so in both places.

## 5. Place figures, tables, and code

Content:

- If the data has only two or three values, give them in a sentence. Do not make a chart or a table.
- In the body, show data as a chart that tells what its data table tells. Put the data table in the appendix, and refer to it below the chart: "The values are in appendix 2.1". Keep in the body only tables of text, such as a list of terms or the feedback table.
- Put code, logs, and long listings in the appendix, unless they are the subject of the report. In the body, describe what the code does in one sentence and refer to the appendix.
- Before each figure or table, say what question it answers.
- After each figure or table, write its reading: the one or two numbers that carry the message, what they mean, and the consequence for the next step.
- Write the chart title as a sentence with the conclusion. Write the caption as what the chart measures, with its units.
- Give each entity one name and one color in every table, figure, and paragraph.

Placement: put each figure and table next to the first paragraph that mentions it, never before that paragraph and never inside a paragraph. The reading flow has priority over a full page. Choose the first layout that keeps the float on the same page as its paragraph:

1. Full width, directly after the paragraph, if it fits in the rest of the page. In LaTeX, use `[H]` of the `float` package.
2. Beside the paragraph, with the text around it, if the chart stays readable at about half the text width: a bar chart with few bars, a small line chart, a short table. In LaTeX, put `\begin{wrapfigure}{r}{0.45\textwidth}` of the `wrapfig` package directly before the paragraph. The paragraph must be at least as tall as the figure, with no list or heading next to it.
3. Side by side, if two charts or a chart and a table belong to the same paragraph. Put them in one figure, in two `minipage` blocks of `0.48\textwidth`, with one caption each.
4. Smaller, if a lower height keeps all labels readable. Export the chart again with the new size. Do not scale the image, because that shrinks its text.
5. On the next page, directly after the page break, if no other layout fits. Accept the white space, and do not move text around the float.

## 6. Apply the visual style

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

For a LaTeX report, copy `assets/template.tex`. It has the preamble, the title page, and the start of the introduction. In the preamble, change only the values in `\newcommand` and the `babel` language. Write each placeholder of the title page in the language of the report. Do not use `\maketitle`, because the title page needs the running header and footer. Use `\head{}` for header cells, `\hl{}` for the one highlighted value, `\rowrule` between rows, and the `mainquestion` environment for the main question.

## 7. Revise as the reader

Before you build, read the whole text once as the reader from step 1, from start to end:

1. At each paragraph, ask: does the reader know why this paragraph comes now? If not, fix the first sentence or move the paragraph.
2. Mark each term that the reader does not know at that point. Define it, or replace it with plain words.
3. Delete each sentence that repeats an earlier one, unless it reminds the reader of a fact from more than a few pages back.
4. Delete each sentence that the reader does not need to reach the answer.
5. Make sure that the abstract alone gives the answer.

## 8. Build and inspect

1. Build the PDF. For LaTeX, first make sure that the fonts of the preamble exist, for example with `fc-list | grep -i "gyre"`. If a font is missing, use a font of the same kind that exists. Then run `latexmk -xelatex -interaction=nonstopmode <file>.tex`. If the build fails, read the log, fix the first error, and build again.
2. Read the log for overfull boxes and missing references, and fix them.
3. Render each page to an image, for example with `pdftoppm -r 60 -png`, and inspect the images. Look for clipped or overlapping text, tables wider than the margins, and empty pages. Make sure that each figure and table comes directly after the paragraph that first mentions it. If a float leaves more than a third of a page empty, try the next layout of section 5. If a figure beside a paragraph overlaps a heading, a list, or the next page, use a full-width layout.
4. Make sure that each number in the text matches the sources.
5. Report the path of the PDF, the number of pages, and each fact that you left out because it was missing.

## Gotchas

- A formal tone is not a clear text. Passive voice, nominalizations such as "the realization of the analysis", and stock phrases such as "it is important to note that" make the text longer and harder to read. Write "we analyzed", not "the analysis was carried out".
- A report that follows the chronological order of the work often puts the answer last and the dead ends in the middle. Give the answer in the introduction, and move the dead ends to the appendix unless they explain a decision.
- Labels such as "Decision." or "Limitation." at the start of each paragraph turn prose into a form. Say what kind of statement it is in the sentence itself.
- Do not write about the sources or your process in the report, such as "the notes do not give this number". The reader does not know the notes. Leave the fact out of the text, and list it in the final reply.
- `babel` with `spanish` names tables "Cuadro" unless the option `es-tabla` is set. The template sets it.
- A `wrapfigure` next to a page break, a list, or a section heading overlaps the text or leaves a hole. Check each one in the rendered pages.
