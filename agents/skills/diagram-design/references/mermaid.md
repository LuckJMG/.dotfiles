# Mermaid

## Page setup

Put the diagram in a fenced block with the language `mermaid`. Put the title and the configuration in the frontmatter, and the accessible title and description right after the diagram keyword:

````markdown
```mermaid
---
title: Refund approval, from request to payment
config:
  theme: neutral
---
flowchart TD
  accTitle: Refund approval
  accDescr: A refund over 100 dollars needs a manager approval before the payment.
  request["Customer requests refund"] --> check{"Amount over $100?"}
  check -- "No" --> pay["Pay refund"]
  check -- "Yes" --> approve["Manager approves"]
  approve --> pay
```
````

- The opening `---` must be alone on its line. A malformed frontmatter breaks the diagram, and a misspelled config key is ignored with no error.
- Do not use `%%{init: ...}%%` directives. They are deprecated since v10.5. Use `config:` in the frontmatter.
- `accTitle` and `accDescr` become the `<title>` and `<desc>` of the SVG, which screen readers read. They work in all diagram types. For a description of several lines, write `accDescr { ... }` with no colon.
- Use short ids (`check`, `pay`) and put the label in brackets. Quote each label with `"..."`, because parentheses, commas, colons, and other punctuation break an unquoted label.
- Do not use `end` as an id or an unquoted label in a flowchart, a state diagram, or a sequence diagram, because it closes a block. Write `done` or `"End"`.
- An id that starts with `o` or `x` right after `---` makes a circle or cross arrowhead (`A---oB`). Put a space or use another id.
- Write `#quot;` for a double quote inside a label, `#35;` for `#`, `#59;` for `;`, and `<br>` for a line break.
- A label in backticks inside quotes is Markdown: `a["`**Bold** and _italic_`"]`. Markdown labels wrap automatically.
- Mermaid wraps a label at about 200 px and can break a command in the middle (`git diff --stat` becomes `git diff --` and `stat`). Keep code in a label short, or put it in the text around the diagram.
- `%%` starts a comment. Put it on its own line, and do not put `{}` in it.

## Versions and renderers

GitHub, GitLab, and wikis bundle their own Mermaid version, often older than the latest. A new keyword fails there with a parse error, and a new default changes the layout.

- Mermaid 12 uses ELK as the default layout for flowchart, state, class, ER, and requirement diagrams, with the theme `redux-color` and the look `neo`. Older versions use `dagre`, the theme `default`, and the look `classic`.
- If the renderer is not Mermaid 12, or is unknown, render the local check with `config: layout: dagre` so that it matches, and use only syntax that the target supports. The version notes below say when a feature appeared.

## Layout control

Mermaid places the nodes. You control the layout only through these means:

- Direction: `TD` (top down) or `LR` (left to right). A `subgraph` can set its own `direction`, but only if no node inside it links to a node outside it. Else Mermaid ignores the subgraph direction with no error.
- Order: declare the main path first, as one chain (`a --> b --> c --> d`), then the branches and loops. Nodes appear in the order of their first mention, and the first chain stays straight.
- Groups: `subgraph id ["Title"] ... end` draws a labeled box around its nodes.
- Invisible link: `A ~~~ B` adds a link with no line, so B goes one rank below A, as with a normal link. Use it to push a node down or to keep two chains in order. To put two nodes in the same rank, give them the same predecessor.
- Engine: `config: layout: elk` (default in v12) gives fewer crossings in large graphs. `layout: dagre` gives the classic result. Layout and look apply to flowchart, state, class, ER, and requirement diagrams.
- Fixed placement: if the layout must not move the shapes, such as stacked layers of a system, use a `block` diagram with `columns N`.

If the result still has crossings that you cannot remove with order and subgraphs, split the diagram or use draw.io.

## Style

```text
classDef focus fill:#dae8fc,stroke:#6c8ebf,color:#000
classDef context fill:#f5f5f5,stroke:#666666,color:#000
class pay,approve focus
```

- Define classes once at the end, and assign them with `class id1,id2 name` or `id:::name`.
- Line styles: `-->` solid, `-.->` dotted, `==>` thick, `---` no arrowhead. Edge label: `A -- "text" --> B` or `A -->|text| B`. Style one edge by its position in the code: `linkStyle 2 stroke:#b85450`.
- Theme: `neutral` for black and white print. To set the palette for the whole diagram, use `theme: base` with `themeVariables`. They work only with `base`, and only with hex colors (`"#dae8fc"`, not `blue`).
- Edge labels: by default, Mermaid draws a tight grey box behind each edge label. To show the label with no visible box and a gap in the line, add this line under `config:` in the frontmatter, with the page color:

  ```yaml
  themeCSS: ".edgeLabel, .edgeLabel p, .labelBkg { background-color: #ffffff !important; } .edgeLabel p { padding: 2px 6px; }"
  ```

- `look: handDrawn` gives a sketch style. Use it only if the user asks for a draft look.

## Syntax by type

Flowchart node shapes: `["step"]` rectangle, `("step")` rounded, `{"question?"}` diamond, `(["start"])` stadium for start and end, `[("store")]` cylinder, `[["subprocess"]]` subroutine, `[/"input"/]` parallelogram, `(("event"))` circle. From v11.3, `id@{ shape: doc, label: "Invoice" }` gives about 40 more shapes, such as `doc`, `docs`, `cyl`, `fork`, `delay`, `cloud`, and `text`. Icons in nodes (`icon: "fa:user"`) need icon packs that most renderers do not load, so do not use them.

Sequence:

```text
sequenceDiagram
  autonumber
  actor customer as Customer
  participant api as Order API
  participant db@{ "type": "database" }
  customer->>api: Place order
  activate api
  api->>db: Reserve stock
  alt in stock
    api-->>customer: Confirmation
  else out of stock
    api-->>customer: Back-order notice
  end
  deactivate api
```

- `->>` call, `-->>` return, `-)` asynchronous, `-x` lost or failed message.
- Blocks: `alt/else`, `opt`, `loop`, `par/and`, `critical`, `break`, each closed with `end`. `Note right of api: text`.
- Participant types: `database`, `queue`, `boundary`, `control`, `entity`, `collections`.
- `create participant c` must come right before the message that creates `c`. `destroy c` ends its lifeline.
- `box rgb(220,232,252) Backend ... end` groups participants. A hex color does not work in `box`, because `#` starts a comment.

Class:

```text
classDiagram
  class Order {
    +String id
    -List~Line~ lines
    +total() Money
  }
  Payment <|-- CardPayment
  Order "1" *-- "1..*" Line
  Customer "1" --> "0..*" Order : places
```

- `<|--` inheritance, `..|>` realization, `*--` composition, `o--` aggregation, `-->` association, `..>` dependency.
- A member is an operation only if it has `()`. Generics use `~T~`, and a comma inside the generic is not supported.

State:

```text
stateDiagram-v2
  [*] --> waiting
  waiting --> paid : payment received
  waiting --> cancelled : timeout [after 24 h]
  paid --> [*]
```

- `state "Long name" as id`, `state id { ... }` for a composite state, `--` between concurrent regions, `<<choice>>`, `<<fork>>`, `<<join>>`.
- A transition cannot connect substates of two different composite states.

ER:

```text
erDiagram
  CUSTOMER ||--o{ ORDER : places
  ORDER ||--|{ LINE : contains
  ORDER {
    string id PK
    string customer_id FK
    date created
  }
```

Ends: `||` exactly one, `|o` zero or one, `}|` one or more, `}o` zero or more. `--` identifying (solid), `..` non-identifying (dashed). A column can have two keys: `PK, FK`. An attribute type cannot contain `"`.

C4: `C4Context`, `C4Container`, `C4Component`, `C4Dynamic`, `C4Deployment`, with `Person()`, `System()`, `System_Ext()`, `Container()`, `ContainerDb()`, `Component()`, `Rel()`, and `Boundary()` blocks. The layout follows the order of the statements, with 4 shapes and 2 boundaries per row by default. Change it with `UpdateLayoutConfig($c4ShapeInRow="3", $c4BoundaryInRow="1")`. Legends, tags, and sprites are not supported.

Architecture (`architecture-beta`, v11.1):

```text
architecture-beta
  group api(cloud)[API]
  service gateway(internet)[Gateway] in api
  service app(server)[App] in api
  service db(database)[Orders DB] in api
  gateway:R --> L:app
  app:R --> L:db
```

Only the icons `cloud`, `database`, `disk`, `internet`, and `server` work without icon packs.

Other diagram types:

- `timeline`: dated events, grouped in sections.
- `journey`: the steps that a user takes, each with a score from 1 to 5, to find the weak steps.
- `requirementDiagram`: requirements and their relations (contains, satisfies, verifies, derives, refines, traces, copies). Put each field on its own line.
- `gitGraph`: branches, commits, and merges.
- `block`: shapes in a fixed grid of `columns N`.
- `packet`: the bit fields of a protocol header or a register.
- `mindmap`: indentation sets the level, `root(("Topic"))`.
- `kanban`: columns of tasks.
- `gantt`: tasks on a time axis. An invalid duration is ignored with no error.
- `xychart`, `sankey`, `quadrantChart`, `radar`, and `treemap` are charts of numeric data, not diagrams.

## When Mermaid is the wrong format

Use draw.io instead if the diagram needs one of these:

- BPMN notation, which Mermaid does not have.
- Cloud or network vendor icons (AWS, Azure, GCP, Cisco), because Mermaid icon support needs icon packs that most renderers do not load.
- Exact positions, such as a floor plan, a rack, or a layout that the user wants to edit by hand.
- Several linked pages, such as a C4 model with one page per level and links between pages.
- More than about 25 nodes, because the automatic layout then crosses many edges.
