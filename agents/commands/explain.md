---
description: Explain a paper, a method, or a topic so that the user understands each part and the whole, with diagrams, charts, and tables where they help. Writes a PDF report only if the user asks for one. Argument: the topic or the file, and optionally the hard part, the work to relate it to, or "informe".
allowed-tools: Read, Grep, Glob, Edit, Write, Bash
---

Explain a paper, a method, or a topic to the user. The goal is that the user understands each part and the whole.

Input: $ARGUMENTS

If the input is empty, ask what to explain. Do not guess.

## Skills

Load these skills and follow them:

- `document-writing` for the wording.
- `diagram-design` for each diagram.
- `data-visualization` for each chart and table.
- `engaging-read` only if the input asks for a report, a PDF, or a document ("informe"). It then sets the structure and the build. If two skills give different rules for the format of a table or a figure, follow `engaging-read`.

## Steps

1. Read the source in full: the paper or the files of the input. If the input is a topic with no file, read the part of the official documentation or of a primary source that covers it, and name that source at the end. If you add a claim that the source does not make, say so in the text. Do not explain from earlier notes. Make sure that each number of a worked case is correct, for example with a short script. If a fact comes from a summary of a subagent, make sure that it agrees with the source.
2. Find what the user must understand. If the input names a hard part, center the explanation on it. Otherwise, use the main idea of the source.
3. If the input names work of the user, such as a proposal or a thesis folder, read it too.
4. Plan the sequence. Each part uses only ideas that earlier parts explain.
5. Explain:
   - Explain each idea with one small concrete case first: real numbers, a small input, and its output. Give the general form or the notation only after the case.
   - Define each term, acronym, and symbol at its first use.
   - Use a diagram for a flow, a structure, or a step that changes data. Use a chart or a table for a comparison of numbers.
   - If the input asks for a relation to the work of the user, end with what the source gives to that work, what it does not cover, and how the two compare.

## Output

Without a request for a report, answer in the chat with the chat style of the global instructions. Use `document-writing` only for the flow between sentences. Draw each diagram as a `mermaid` block, and write math as inline LaTeX (`$x_i$`). Choose the chart format for the chat as `data-visualization` says. Write no files except a temporary check script.

With a request for a report, write it and build the PDF as `engaging-read` says. Put it next to the source or in the folder that the input names. In the reply, give the path of the PDF and one sentence on the sequence of the report.

Write in the language of the user.
