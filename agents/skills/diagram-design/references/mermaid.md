# Mermaid

## Page setup

Put the diagram in a fenced block with the language `mermaid`. A title goes in the frontmatter:

````markdown
```mermaid
---
title: Refund approval, from request to payment
---
flowchart TD
  request["Customer requests refund"] --> check{"Amount over $100?"}
  check -- "No" --> pay["Pay refund"]
  check -- "Yes" --> approve["Manager approves"]
  approve --> pay
```
````

- Use short ids (`check`, `pay`) and put the label in brackets. Quote each label with `"..."`, because parentheses, commas, colons, and other punctuation break an unquoted label.
- Do not use `end` as an id or an unquoted label in a flowchart or a state diagram, because it closes a block. Write `done` or `"End"`.
- An id that starts with `o` or `x` right after `---` makes a circle or cross arrowhead (`A---oB`). Put a space or use another id.
- Write `#quot;` for a double quote inside a label, and `<br>` for a line break.
- Mermaid wraps a label at about 200 px and can break a command in the middle (`git diff --stat` becomes `git diff --` and `stat`). Keep code in a label short, or put it in the text around the diagram.

## Layout control

Mermaid places the nodes. You control the layout only through these means:

- Direction: `TD` (top down) or `LR` (left to right). A `subgraph` can set its own `direction`.
- Order: declare the main path first, as one chain (`a --> b --> c --> d`), then the branches and loops. Nodes appear in the order of their first mention, and the first chain stays straight.
- Groups: `subgraph id ["Title"] ... end` draws a labeled box around its nodes.
- Alignment: an invisible link `A ~~~ B` puts two nodes in the same rank without a line.
- Engine: `config: layout: elk` in the frontmatter gives fewer crossings in large graphs. Some renderers, such as older GitHub versions, do not support it. Use the default if the destination is unknown.

If the result still has crossings that you cannot remove with order and subgraphs, split the diagram or use draw.io.

## Style

```text
classDef focus fill:#dae8fc,stroke:#6c8ebf,color:#000
classDef context fill:#f5f5f5,stroke:#666666,color:#000
class pay,approve focus
```

- Define classes once at the end, and assign them with `class id1,id2 name` or `id:::name`.
- Line styles: `-->` solid, `-.->` dotted, `==>` thick, `---` no arrowhead. Edge label: `A -- "text" --> B` or `A -->|text| B`.

## Syntax by type

Flowchart node shapes: `["step"]` rectangle, `("step")` rounded, `{"question?"}` diamond, `(["start"])` stadium for start and end, `[("store")]` cylinder, `[["subprocess"]]` subroutine, `[/"input"/]` parallelogram, `(("event"))` circle.

Sequence:

```text
sequenceDiagram
  autonumber
  actor customer as Customer
  participant api as Order API
  customer->>api: Place order
  activate api
  alt in stock
    api-->>customer: Confirmation
  else out of stock
    api-->>customer: Back-order notice
  end
  deactivate api
```

`->>` call, `-->>` return, `-)` asynchronous. Blocks: `alt/else`, `opt`, `loop`, `par/and`, `critical`, `break`, each closed with `end`. `Note right of api: text`.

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

`<|--` inheritance, `..|>` realization, `*--` composition, `o--` aggregation, `-->` association, `..>` dependency.

State:

```text
stateDiagram-v2
  [*] --> waiting
  waiting --> paid : payment received
  waiting --> cancelled : timeout [after 24 h]
  paid --> [*]
```

`state "Long name" as id`, `state id { ... }` for a composite state, `--` between concurrent regions, `<<choice>>`, `<<fork>>`, `<<join>>`.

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

Ends: `||` exactly one, `|o` zero or one, `}|` one or more, `}o` zero or more. `--` identifying (solid), `..` non-identifying (dashed).

Other types: `mindmap` (indentation sets the level, `root(("Topic"))`), `timeline`, `gantt`, `gitGraph`, `C4Context` and `C4Container` (`Person()`, `System()`, `System_Ext()`, `Container()`, `Rel()`), `architecture-beta`, `block-beta`.

## When Mermaid is the wrong format

Use draw.io instead if the diagram needs one of these:

- BPMN notation, which Mermaid does not have.
- Cloud or network vendor icons (AWS, Azure, GCP, Cisco), because Mermaid icon support needs icon packs that most renderers do not load.
- Exact positions, such as a floor plan, a rack, or a layout that the user wants to edit by hand.
- Several linked pages, such as a C4 model with one page per level. Mermaid C4 is experimental and its automatic layout often overlaps elements.
- More than about 25 nodes, because the automatic layout then crosses many edges.
