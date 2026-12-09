# Notation by diagram type

Use the notation of the type exactly. A reader who knows the notation reads a wrong shape as a wrong meaning.

## Flowchart

- Oval: start and end. Rectangle: a step, as a verb and a noun ("Check stock"). Diamond: a decision, as a question with a label on each branch ("Yes", "No"). Parallelogram: input or output with an external party. Cylinder: stored data. Rectangle with a wavy base: a document. Rectangle with double side bars: a subprocess on another page.
- One arrowhead per connector, in the direction of the flow.
- If several people or teams do the steps, put one swimlane per team, so the reader sees who does each step.
- Put a subprocess with more than a few steps on its own page, and link the subprocess shape to it.

## BPMN

- Use it for a business process that people outside engineering read, or when the organization requires BPMN.
- Pool: an organization. Lane: a role inside it. Circle: an event (thin start, thick end). Diamond: a gateway (X exclusive, + parallel, O inclusive). Rounded rectangle: a task. A `+` on a task: a collapsed subprocess.
- Sequence flow: solid line with a filled arrowhead, only inside one pool. Message flow: dashed line between pools, round tail and open arrowhead.
- Label each flow that leaves a gateway. Show only the tasks that matter, and collapse the pools that are out of scope.
- Use the BPMN library shapes (`mxgraph.bpmn.*`).

## Sequence diagram

- Use it for the order of messages between participants in one scenario. If only the order of actions matters, use an activity diagram or a flowchart.
- Participants across the top, labeled `name: Role`. A dashed lifeline below each one. Time runs downward.
- Solid line with a filled arrowhead: a call. Dashed line with an open arrowhead: a return (optional). A narrow box on a lifeline: the time that the participant is active.
- Frames: `alt` (if/else), `opt` (optional), `loop`, `par` (parallel), `ref` (a sequence on another page). Put the condition in brackets: `[total > 1000]`.
- Number messages if the text refers to them: `1.2: reserve()`.

## UML class diagram

- Three compartments: name, attributes `name: Type`, operations `name(p: Type): Type`. Visibility: `+` public, `-` private, `#` protected, `~` package. Italic: abstract. Underline: static.
- Inheritance: solid line, open triangle at the parent. Implementation: dashed line, open triangle. Dependency: dashed line, open arrow. Association: solid line, with multiplicity (`1`, `0..*`) and role at each end.
- Composition (the part cannot exist alone): filled diamond at the whole. Aggregation (the part can exist alone): open diamond at the whole.
- For feedback on a design, show only names and relations. Add attributes and operations only when the reader implements or changes the classes.

## UML activity diagram

- Use it for control flow with parallel paths. Filled circle: start. Circle with a ring: end. Rounded rectangle: action. Diamond: decision or merge. Thick bar: fork or join. Partitions: who does the action.
- Guards on branches in brackets: `[approved]`. Solid arrow: control flow. Dashed arrow: object flow.

## State machine

- Use it for the states of one object or system and the events that change them, including failure and recovery.
- Filled circle: initial state. Circle with a ring: final state. Rounded rectangle: a state, named as a condition ("Waiting for payment").
- Transition label: `event [guard] / action`. The event is required, the other parts are optional.
- A composite state holds substates. A dashed line inside a state separates concurrent regions.

## Use case diagram

- Use it for who uses the system for which goals, to agree on scope. Do not use it for order or timing.
- Stick figure: actor, outside the system box. Oval: a use case, as a verb phrase. Rectangle: the system boundary.
- Dashed arrows labeled `<<include>>` or `<<extend>>`. Open triangle: an actor or use case that specializes another.

## Component and deployment diagrams

- Component: a box with `<<component>>` or the component icon, else it reads as a class. Lollipop: a provided interface. Socket: a required interface. Small square on the edge: a port.
- Deployment: 3D boxes for nodes (servers, devices), with the artifacts that run on them inside.
- For the columns of database tables, use an ER diagram.

## ER diagram

- Use it to design or document a database. Each entity is a table with one row per column, and the key marked (`PK`, `FK`).
- Crow's foot notation at the ends: one, zero or one, one or many, zero or many. Connect the edge to the key row, not to the table, so that the reader sees which column joins.

## Data flow diagram

- Use it for how data moves between external entities, processes, and stores, without control flow or decisions.
- Rectangle: external entity. Circle or rounded rectangle: a numbered process. Open-ended rectangle: a data store. Arrow: a data flow, labeled with the data.
- Level 0 (context) shows the system as one process with its external entities. Each lower level expands one process on its own page, with the same number prefix.

## C4 model

- Level 1, context: people, the system, and the external systems. Level 2, container: the applications and databases inside the system, with technology. Level 3, component: the parts of one container. Level 4, code: use UML class or ER.
- Each element: name, type and technology in brackets, and one line of description. Each relationship: a verb phrase and the protocol ("Reads orders [SQL]").
- Put one level on each page, link the pages, and give each page a legend. Draw external systems in grey.

## Network and cloud architecture

- Group by boundary: region, VPC, subnet, security zone, or site. A group is a container with a label, so that its members move with it.
- Use the provider library shapes (`mxgraph.aws4.*`, `mxgraph.azure.*`, `mxgraph.gcp2.*`, `mxgraph.cisco.*`), because readers recognize the icons. Do not mix icon sets.
- Label connections with the protocol or port if it matters. Write IPs and names as text next to the device.

## Tree, mind map, org chart, concept map

- Tree and org chart: one root at the top, one parent per node, levels aligned. An org chart shows reporting lines only.
- Mind map: one central topic, branches outward, short keywords.
- Concept map: each connector has a verb label, so that node, label, and node read as a sentence ("Customer places Order").

## Other types

- Venn: two or three equal circles with transparent fill (`opacity=50`), text in each region.
- Timeline: one axis, milestones as points with date and name. Horizontal for slides, vertical for documents.
- Dependency graph or mapping: arrows from the dependent to the dependency, or from the source to the target. Keep each level in one column (left to right) or one row (top to bottom). Order the items in each column so that the edges do not cross, and group the targets of one owner in a labeled container.
- Threat model: a data flow diagram with trust boundaries as dashed containers. For one asset, an attack tree with the threat at the root.
