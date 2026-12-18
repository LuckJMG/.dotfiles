---
name: diagram-design
description: Choose, draw, and review diagrams that a reader understands at a glance, and write them as Mermaid or draw.io files, by the medium. Use when the user asks for a diagram, flowchart, process map, swimlane, BPMN, sequence, class, state, activity, use case, ER, data flow, C4, architecture, network, cloud, org chart, mind map, or dependency diagram, or asks to "draw how this works", "show the flow", "map the architecture", "document the database", or fix a messy or confusing diagram, also when a document or README needs a picture of a system or a process. Covers the choice of diagram type, abstraction level, notation, layout, connectors, labels, color, splitting into pages, Mermaid syntax, the draw.io XML format, and a draw.io file checker. Do not use it for charts of numeric data.
metadata:
  sources: |-
    draw.io documentation, best practices (https://www.drawio.com/docs/best-practice/)
    draw.io documentation, diagram types (https://www.drawio.com/docs/diagram-types/)
    draw.io documentation, file format and diagram generation (https://www.drawio.com/docs/reference/)
    Mermaid documentation (https://mermaid.js.org/)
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
- If a diagram needs more than 25 shapes, split it. Draw an overview, and one detail diagram for each overview element that needs it.

## 4. Lay out

- Choose one flow direction: top to bottom for documents and print, left to right for slides and wide screens.
- Put the main path in one straight line. Branches leave the main path and come back to it. A loop is one edge back to the earlier step, labeled with its condition ("Change requested"). Show a step that repeats for each item once, in a loop or with "for each" in its label, not once per item.
- If one column passes about 12 nodes, the diagram gets too tall to read on one screen. Draw an overview with one node for each phase, and one detail diagram for each phase that needs it.
- If a group has a name or a boundary (a team, a subnet, a container), draw a labeled box around it.
- Avoid edge crossings. Reorder the elements before you add bends. If two edges must cross, make the crossing at a right angle.
- Draw no edge through a shape, and let no label overlap a line or a shape.
- Show an edge label with no visible box. Give its background the page color and a padding of about 2 px by 6 px, so that the line stops before the text and does not touch it.

In draw.io, you also place each shape: align shapes in rows and columns on a 10 px grid, give shapes of the same kind the same size, and leave at least 40 px between shapes. In Mermaid, the renderer places the nodes, and you control the layout with the direction, the order of declaration, and subgraphs.

## 5. Style

- In draw.io, use orthogonal connectors (`edgeStyle=orthogonalEdgeStyle`) for flows and architecture. Give all connectors the same line width and arrowhead. Use a dashed line only with one meaning, such as optional, asynchronous, or external.
- Use color only if it carries a meaning, and keep that meaning on all pages. Draw the main path or the system in focus in one color, and the context in grey. Use at most four colors, and do not use color as the only signal: add a label or a shape.
- If the diagram uses colors, line styles, or icons that the reader can misread, add a legend.
- Give the page a title that states the question or the scope, such as "Refund approval, from request to payment".

## 6. Write the diagram

Choose the format by the medium where the diagram goes. The diagram must integrate with that medium: render in place, stay editable there, and match its other figures.

| Medium | Format |
|---|---|
| No medium given, Markdown on GitHub or GitLab, a wiki, or docs next to the code | Mermaid: a block in the document, or a `.mmd` file rendered to SVG or PNG if the medium needs an image |
| The diagram needs BPMN, vendor icons (AWS, Azure, GCP, Cisco), exact positions, several linked pages, or more than 25 nodes | `.drawio` file, exported to SVG, PNG, or PDF if the medium needs an image |
| A project that already has diagrams | The format of the existing diagrams |
| The user names a format | That format |

Write Mermaid by default, because it is plain text: it lives next to the code and the documents, shows in a diff, and renders in Markdown on GitHub, GitLab, and most wikis. Before you write it, read [references/mermaid.md](references/mermaid.md). Put it in a ```` ```mermaid ```` block in the target document, or in a `.mmd` file if there is no document.

Before you write draw.io XML, read [references/drawio-xml.md](references/drawio-xml.md). Give each shape its final position and size in the file, because draw.io runs no layout when it opens a file. Compute the positions from your grid: column `x = 40 + col * (width + gap)`, row `y = 40 + row * (height + gap)`. Inside a container, compute the same grid from the top left of the container, below its title bar. To fan one source out to many targets, give each target its own edge from the same source.

## 7. Check

For Mermaid:

1. Render the diagram to a PNG and look at the image: `mmdc -i diagram.mmd -o diagram.png -s 2`. If `mmdc` is not installed and Node.js is, run `npx -y @mermaid-js/mermaid-cli@12.2.0` with the same flags. The first run downloads a headless browser. For blocks inside a Markdown file, run `mmdc -i doc.md -o /tmp/out.md -e png -s 2`: it renders each block to `/tmp/out-1.png`, `/tmp/out-2.png`, and so on.
2. If the render fails, read the first line of the error: it names the tokens that the parser expected. Ignore the stack trace lines that start with `at`. Look for crossings, edges through nodes, and labels on lines in the image, and fix them with the direction, the order, or subgraphs.
3. If you cannot render, read the code against the gotchas of the reference: quoted labels, no `end` as an id, and one `end` for each block.

For draw.io:

1. Run the checker and fix each error and warning:

   ```bash
   python3 scripts/check_drawio.py path/to/diagram.drawio
   ```

   It reports broken references, duplicate ids, missing geometry, overlapping shapes, shapes without a matching perimeter, unlabeled decision branches, long labels, crowded pages, and possible edge crossings or edges through shapes. It approximates each edge as straight lines between centers and waypoints, so a "possible" finding can be false for an orthogonal edge. Exit code 1 means errors.
2. If a draw.io desktop app is installed, export a PNG and look at it: `drawio -x -f png -o out.png diagram.drawio`. Look for crossings, edges through shapes, and labels on lines.

For both:

1. Read the diagram against the question of step 1. If an element does not help to answer it, remove it.
2. Walk the source and the render side by side, step by step, and make sure that the order matches.
3. If the user asks for a change, change only what they asked for, and keep the ids and positions of the other elements.

## Gotchas

- A diagram generated from a description often has elements that the system does not have. Make sure that each element exists in the source.
- Keep the order and the steps of the source, also when the source is vague. Do not reorder steps to make a cleaner drawing. Name the ambiguity in the reply.
- GitHub, GitLab, and wikis often run an older Mermaid than the local renderer. Since Mermaid 12, the default layout is ELK, so a local render of a flowchart, state, class, or ER diagram can differ from the one on the target. If the target is not Mermaid 12 or is unknown, check these types with `layout: dagre` and use only syntax that the target supports.
- In Mermaid, an unquoted label with parentheses, a colon, or a comma breaks the diagram, and `end` as a node id closes the block.
- draw.io ignores an unknown or misspelled style key with no error. Copy style keys from the reference.
- An unescaped `&`, `<`, or `>` in a label breaks the whole file. With `html=1`, the label HTML must be XML-escaped.
- A shape in a container has `x` and `y` relative to the container, not to the page.
- An ellipse or a diamond without its `perimeter` makes edges stop at the invisible bounding box, so arrows end in the air.
- Layouts in a container style (`childLayout`) do not run when the file opens. Without explicit geometry, all shapes sit at 0,0.
- A rounded rectangle and a sharp rectangle mean different things in some notations: a UML activity action is rounded, and a flowchart step is sharp. Choose by the notation and keep it.
