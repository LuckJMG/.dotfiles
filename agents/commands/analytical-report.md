---
description: Write an analytical report that answers one question with data, and build it as a PDF in a fixed academic style. Optional argument: the topic, the data, or the folder of the analysis.
allowed-tools: Read, Grep, Glob, Edit, Write, Bash
---

Write an analytical report and build it as a PDF. The report answers one question with data, for example a university data project, a model study, or a technical analysis.

Input: $ARGUMENTS

If the input is empty, use the analysis in the current folder: notebooks, scripts, data, and earlier drafts.

Load the `formal-report` skill and follow it for the facts, the skeleton, the clarity rules, the placement of figures and tables, the visual style, and the build. For each chart, also follow the `data-visualization` skill if it is installed. The rules below add what a data analysis needs. If a rule here conflicts with a skill, follow the rule here. If `formal-report` and `data-visualization` give different rules for the format of a table or a figure, such as the caption, the lines, or the colors, follow `formal-report`.

## Facts of the data

Also collect these facts:

- The data: source, author, period, unit of observation, and number of records.
- The order of the analysis, for example the cells of the notebook.

Compute each number in the report from the data or take it from the outputs of the analysis.

## Body sections

Replace the body of the skeleton with these sections, in this order. Keep only the sections that the question needs. For example, a descriptive question has no model, so drop sections 3 to 5 and the second method:

1. Data description and cleaning. State what one row is. Give a table of the variables with name, type, and description. Give each quality check as a list item with its consequence, and with its number only if the number changes a decision: missing values, duplicates, inconsistent names. Show the coverage over time and the distribution of the main measure. End with the cleaning decision and its reason, with the label "**Cleaning decision.**".
2. Exploration. One section for each sub-question that leads to the model.
3. Built variables. If a variable does not come in the data, explain how the authors built it. Give the rules in order, how the authors validated it, a summary chart, and its limitation.
4. Model variables. Change the unit of analysis if the question needs it. Define each variable with a formula and the dimension of the question that it measures. Justify each discarded variable with a number, for example a correlation.
5. Model. Explain why this family of models fits the problem. Give the preprocessing and its reason, how the method works in one paragraph, the criteria for each parameter in a chart with the chosen value highlighted, and a comparison with a second method.
6. Results. Give the rule that names each result, for example a group. Give a profile chart with the defining value highlighted, then one list item for each result with the number that defines it. Report the quality of each result, and name the weakest one. Give concrete examples.
7. Robustness. One subsection for each check. Give the number, what changes, and why. Close the open points from earlier sections here.

In the abstract, also name the variables that the authors built. In the conclusion, also say what distinguishes the results.

## Metrics

- Interpret each key metric with a published threshold, and cite it. For example, a silhouette between 0.26 and 0.50 indicates a weak structure (Kaufman and Rousseeuw, 1990). If you cannot check the threshold in a source, say in the text that it is unverified, because thresholds change between editions.
- For a weak result, also say which check confirms it.
- If the data does not explain a pattern, say so.

## Appendix

Also include these items in the appendix:

- The theory of each method: the formula, a "Where:" list for the symbols, how to read the value, and the library function that computes it.
- The design decisions for the charts.
- Reproducibility: the files, the order of execution, the random seeds, and the outputs.

In the bibliography, include the data source and each method that the report cites.
