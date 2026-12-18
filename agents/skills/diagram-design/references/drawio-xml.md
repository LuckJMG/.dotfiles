# draw.io XML

## Structure

```xml
<mxfile>
  <diagram id="overview" name="Overview">
    <mxGraphModel>
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <mxCell id="start" value="Order received" style="ellipse;whiteSpace=wrap;html=1;perimeter=ellipsePerimeter;" vertex="1" parent="1">
          <mxGeometry x="40" y="40" width="140" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="check" value="In stock?" style="rhombus;whiteSpace=wrap;html=1;perimeter=rhombusPerimeter;" vertex="1" parent="1">
          <mxGeometry x="50" y="160" width="120" height="80" as="geometry"/>
        </mxCell>
        <mxCell id="e1" style="edgeStyle=orthogonalEdgeStyle;html=1;" edge="1" parent="1" source="start" target="check">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

- `mxfile` holds one `diagram` per page. Each page holds one `mxGraphModel` with one `root`. For a single page, a bare `<mxGraphModel>` as the root element also opens.
- Cells are flat siblings under `root`. Each cell names its `parent`. Cell `0` is the root and cell `1` (parent `0`) is the default layer. Both must exist.
- A later cell draws on top of an earlier one. Write containers before their children, and edges after the shapes that they connect if they must not hide under a shape.
- `id` is unique per page. Use readable ids such as `check-stock`, because the edges and the checker report refer to them.
- A cell has `vertex="1"` (shape or container) or `edge="1"` (connector), never both.
- `value` is the label. With `html=1` in the style, the label is HTML, and the XML must escape it: `&lt;b&gt;Name&lt;/b&gt;`, `&amp;`.
- A shape needs `<mxGeometry x y width height as="geometry"/>` in pixels. `x` and `y` are relative to the parent, and y grows downward.
- An edge needs `<mxGeometry relative="1" as="geometry"/>`. Waypoints go inside it as `<Array as="points"><mxPoint x="" y=""/></Array>`.
- An edge label is a separate vertex with `style="edgeLabel;..."`, `parent` set to the edge id, and geometry `x` from -1 to 1 along the edge. A simpler option: put the label in the `value` of the edge.
- A cell with a link, a tooltip, or custom properties is wrapped in `<UserObject id="..." label="..." link="...">` with the `mxCell` inside it. The inner `mxCell` has no `id`, and the wrapper uses `label`, not `value`.
- A link from a shape to another page: `link="data:page/id,<diagram id>"`. The id must match a `diagram id`.
- Write uncompressed XML with no XML comments. A compressed page (Base64 text inside `diagram`) cannot be read or checked.

## Style string

`key=value;` pairs, case-sensitive. A bare leading token is a named style, such as `ellipse;` or `swimlane;`. Booleans are `0` or `1`. Colors are `#rrggbb` or `none`. An unknown key is ignored with no error, so a typo fails silently.

| Need | Style |
|---|---|
| Text wraps inside the shape | `whiteSpace=wrap;html=1;` |
| Rounded rectangle | `rounded=1;` |
| Ellipse, diamond | `ellipse;perimeter=ellipsePerimeter;`, `rhombus;perimeter=rhombusPerimeter;` |
| Cylinder (data store), document | `shape=cylinder3;`, `shape=document;` |
| Library shape | `shape=mxgraph.<library>.<shape>;`, for example `mxgraph.flowchart.decision`, `mxgraph.aws4.<service>` |
| Orthogonal connector | `edgeStyle=orthogonalEdgeStyle;rounded=0;` |
| Straight connector | no `edgeStyle` |
| Route around shapes | `edgeStyle=orthogonalEdgeStyle;libavoidRouting=1;` |
| Dashed line | `dashed=1;` |
| Arrow heads | `endArrow=classic|block|open|none;startArrow=...;endFill=0` (outline marker) |
| ER crow's foot | `endArrow=ERmany;startArrow=ERmandOne;` and the other ER markers |
| UML inheritance, composition, aggregation | `endArrow=block;endFill=0;`, `endArrow=diamondThin;endFill=1;`, `endArrow=diamondThin;endFill=0;` |
| Edge label with no visible box | `labelBackgroundColor=#ffffff;labelPadding=2 6;` with the page color. An older draw.io ignores `labelPadding`. |
| Container that moves its children | `container=1;` or `swimlane;startSize=30;` |
| Text only | `text;html=1;align=center;verticalAlign=middle;` |
| Fill, line, font | `fillColor=#dae8fc;strokeColor=#6c8ebf;fontColor=#000000;fontSize=12;` |

Use the draw.io theme pairs for fill and stroke, because they keep contrast in light and dark mode: blue `#dae8fc`/`#6c8ebf`, green `#d5e8d4`/`#82b366`, yellow `#fff2cc`/`#d6b656`, orange `#ffe6cc`/`#d79b00`, red `#f8cecc`/`#b85450`, purple `#e1d5e7`/`#9673a6`, grey `#f5f5f5`/`#666666`.

## Layout in containers

`childLayout=stackLayout`, `tableLayout`, or `treeLayout` in a container style arranges its children, but only when a person edits the diagram, not when the file opens. Give each child its final geometry in the file.

## Other inputs

- If the destination renders Mermaid (Markdown on GitHub or GitLab, many wikis), write Mermaid in a code block instead of a file. Use the same rules for type, direction, labels, and size.
- A draw.io page can also come from a link `https://app.diagrams.net/#create=` with JSON `{"type":"xml"|"csv"|"mermaid","data":...}`. Use it only if the user asks for a link.
