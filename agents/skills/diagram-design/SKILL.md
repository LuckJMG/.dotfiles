---
name: diagram-design
description: Choose, draw, and review diagrams that a reader understands at a glance, and write them as draw.io files or Mermaid. Use when the user asks for a diagram, flowchart, process map, swimlane, BPMN, sequence, class, state, activity, use case, ER, data flow, C4, architecture, network, cloud, org chart, mind map, or dependency diagram, or asks to "draw how this works", "show the flow", "map the architecture", "document the database", or fix a messy or confusing diagram, also when a document or README needs a picture of a system or a process. Covers the choice of diagram type, abstraction level, notation, layout, connectors, labels, color, splitting into pages, the draw.io XML format, and a file checker. Do not use it for charts of numeric data.
metadata:
  sources: |-
    draw.io documentation, best practices (https://www.drawio.com/docs/best-practice/)
    draw.io documentation, diagram types (https://www.drawio.com/docs/diagram-types/)
    draw.io documentation, file format and diagram generation (https://www.drawio.com/docs/reference/)
---

# Diagram design

A diagram answers one question for one reader at one level of abstraction. A good diagram is concise, clear, and consistent: the same kind of thing always has the same shape, style, and name.

## 1. Set the question, the reader, and the level

- Write the question in one sentence, for example "Who approves a refund, and in what order?"
- Name the reader and what they know. A notation that the reader does not know needs a legend or a simpler type.
- Choose one level of abstraction: an overview or a detail view. Do not mix them on one page, for example servers next to function names. Put each level on its own page.

## 2. Choose the type

| Question | Type |
|---|---|
| What are the steps and decisions of a process? | Flowchart |
| Who does each step? | Flowchart with swimlanes, or BPMN for business readers |
| In what order do participants exchange messages in one scenario? | Sequence diagram |
| Which states does one object have, and what changes them? | State machine |
| Which steps run in parallel? | UML activity diagram |
| What does the system contain, and what does it talk to? | C4: context, then container, then component |
| Where does each part run, and how is the network split? | Network or cloud architecture |
| How does data move between entities, processes, and stores? | Data flow diagram |
| What are the tables, keys, and relations? | ER diagram |
| What are the classes and their relations? | UML class diagram |
| Who uses the system for which goals? | Use case diagram |
| What depends on what, or which item maps to which? | Dependency graph: sources in one column, targets in the next |
| What is the hierarchy? | Tree or org chart |
| How do ideas relate? | Mind map (one center) or concept map (labeled relations) |

If the type has a standard notation, read [references/diagram-types.md](references/diagram-types.md) before you draw, and follow the notation exactly. If the organization or the field requires a notation, such as BPMN or a standard for its industry, use it.

## 3. List the content from the source

- Take each element and relation from the code, the configuration, the documents, or the user. Do not add a component, step, or connection that the source does not show. If the source does not say, ask, or leave it out and say so in the reply.
- Name each element once and use that name everywhere, in the diagram and in the text around it. Use one naming pattern for each kind of element, for example verb and noun for steps ("Check stock") and nouns for systems.
- Keep labels short: a shape label up to about five words, an edge label up to three. Put details in a legend or a note as a text cell (`text;` style), or in the text of the document.
- If a page needs more than 25 shapes, split it. Draw an overview page, and link each overview shape to a detail page in the same file.

## 4. Lay out

- Choose one flow direction for the page: top to bottom for documents and print, left to right for slides and wide screens. Start at the top left.
- Put the main path in one straight line. Branches leave the main path and come back to it.
- Align shapes in rows and columns on a 10 px grid. Give shapes of the same kind the same size. Leave at least 40 px between shapes, and the same gap between each step of a sequence.
- Use space to group: put related shapes close and leave a larger gap between groups. If a group has a name or a boundary (a team, a subnet, a container), draw a labeled container around it.
- Avoid edge crossings. Reorder the shapes before you add waypoints. If two edges must cross, make the crossing at a right angle.
- Draw no edge through a shape, and let no label overlap a line or a shape.

## 5. Style

- Use orthogonal connectors (`edgeStyle=orthogonalEdgeStyle`) for flows and architecture. Give all connectors the same line width and arrowhead. Use a dashed line only with one meaning, such as optional, asynchronous, or external.
- Use color only if it carries a meaning, and keep that meaning on all pages. Draw the main path or the system in focus in one color, and the context in grey. Use at most four colors, and do not use color as the only signal: add a label or a shape.
- Use one font and at most two sizes: one for labels and a larger one for container titles.
- If the diagram uses colors, line styles, or icons that the reader can misread, add a legend.
- Give the page a title that states the question or the scope, such as "Refund approval, from request to payment".

## 6. Write the file

Write a `.drawio` file by default, because the user can edit it and export it to PNG, SVG, or PDF. If the destination renders Mermaid, such as a Markdown file on GitHub or GitLab, write a Mermaid code block instead, and apply the same rules.

Before you write draw.io XML, read [references/drawio-xml.md](references/drawio-xml.md). Give each shape its final position and size in the file, because draw.io runs no layout when it opens a file. Compute the positions from your grid: column `x = 40 + col * (width + gap)`, row `y = 40 + row * (height + gap)`. Inside a container, compute the same grid from the top left of the container, below its title bar. To fan one source out to many targets, give each target its own edge from the same source.

## 7. Check

1. Run the checker and fix each error and warning:

   ```bash
   python3 scripts/check_drawio.py path/to/diagram.drawio
   ```

   It reports broken references, duplicate ids, missing geometry, overlapping shapes, shapes without a matching perimeter, unlabeled decision branches, long labels, crowded pages, and possible edge crossings or edges through shapes. It approximates each edge as straight lines between centers and waypoints, so a "possible" finding can be false for an orthogonal edge. Exit code 1 means errors.
2. If a draw.io desktop app is installed, export a PNG and look at it: `drawio -x -f png -o out.png diagram.drawio`. Look for crossings, edges through shapes, and labels on lines.
3. Read the diagram against the question of step 1. If an element does not help to answer it, remove it.
4. If the user asks for a change, change only what they asked for, and keep the ids and positions of the other cells.

## Gotchas

- A diagram generated from a description often has elements that the system does not have. Make sure that each element exists in the source.
- draw.io ignores an unknown or misspelled style key with no error. Copy style keys from the reference.
- An unescaped `&`, `<`, or `>` in a label breaks the whole file. With `html=1`, the label HTML must be XML-escaped.
- A shape in a container has `x` and `y` relative to the container, not to the page.
- An ellipse or a diamond without its `perimeter` makes edges stop at the invisible bounding box, so arrows end in the air.
- Layouts in a container style (`childLayout`) do not run when the file opens. Without explicit geometry, all shapes sit at 0,0.
- A rounded rectangle and a sharp rectangle mean different things in some notations: a UML activity action is rounded, and a flowchart step is sharp. Choose by the notation and keep it.
