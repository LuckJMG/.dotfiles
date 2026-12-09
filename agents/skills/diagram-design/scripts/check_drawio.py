#!/usr/bin/env python3
"""Check a draw.io file for structural errors and layout defects.

Usage:
  python3 scripts/check_drawio.py FILE.drawio [--json]

Checks each page for:
  errors:   missing cells 0 and 1, duplicate ids, missing parent, edge with a
            missing source or target, a cell that is both vertex and edge,
            a vertex without width and height, compressed page content.
  warnings: overlapping sibling shapes, a non-rectangular shape without a
            matching perimeter, a decision (rhombus) with two or more outgoing
            edges and an unlabeled branch, a shape label longer than 60
            characters (text cells are exempt), more than 25 shapes on one
            page, and possible edge crossings or edges through shapes.

  Edge paths are approximated as straight lines from the source center through
  the waypoints to the target center. draw.io routes orthogonal edges with
  bends, so a "possible" finding can be false. Fix it by moving shapes, or add
  waypoints that match the real route.

Output: one line per finding (or JSON with --json), then a summary line.
Exit codes: 0 no errors (warnings allowed), 1 errors found, 2 bad usage or
unreadable file.
"""
import json
import re
import sys
import xml.etree.ElementTree as ET

PERIMETERS = {
    "ellipse": "ellipsePerimeter",
    "rhombus": "rhombusPerimeter",
    "triangle": "trianglePerimeter",
    "hexagon": "hexagonPerimeter2",
    "parallelogram": "parallelogramPerimeter",
    "trapezoid": "trapezoidPerimeter",
}
MAX_LABEL = 60
MAX_SHAPES = 25


def parse_style(style):
    out = {}
    for part in (style or "").split(";"):
        if not part:
            continue
        if "=" in part:
            k, v = part.split("=", 1)
            out[k] = v
        else:
            out[part] = "1"
    return out


def plain(text):
    return re.sub(r"<[^>]+>", "", text or "").replace("&nbsp;", " ").strip()


def cells_of(model):
    """Yield (id, attrs, geometry, label) for each cell, unwrapping UserObject/object."""
    root = model.find("root")
    if root is None:
        return
    for el in root:
        if el.tag in ("UserObject", "object"):
            inner = el.find("mxCell")
            attrs = dict(inner.attrib) if inner is not None else {}
            attrs["id"] = el.get("id")
            label = el.get("label", "")
            geo = inner.find("mxGeometry") if inner is not None else None
        elif el.tag == "mxCell":
            attrs = dict(el.attrib)
            label = el.get("value", "")
            geo = el.find("mxGeometry")
        else:
            continue
        yield attrs.get("id"), attrs, geo, label


def overlap(a, b):
    return a[0] < b[0] + b[2] and b[0] < a[0] + a[2] and a[1] < b[1] + b[3] and b[1] < a[1] + a[3]


def absolute(cid, boxes):
    x, y = 0.0, 0.0
    while cid in boxes:
        parent, (bx, by, _, _), _, _ = boxes[cid]
        x, y = x + bx, y + by
        cid = parent
    return x, y


def ancestors(cid, boxes):
    out = set()
    while cid in boxes:
        out.add(cid)
        cid = boxes[cid][0]
    return out


def seg_cross(p1, p2, p3, p4):
    def orient(a, b, c):
        v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return (v > 1e-9) - (v < -1e-9)
    return (orient(p1, p2, p3) * orient(p1, p2, p4) < 0) and (orient(p3, p4, p1) * orient(p3, p4, p2) < 0)


def seg_hits_rect(a, b, r):
    x, y, w, h = r
    if x < a[0] < x + w and y < a[1] < y + h:
        return True
    corners = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    return any(seg_cross(a, b, corners[i], corners[(i + 1) % 4]) for i in range(4))


def check_paths(cells, boxes, add):
    rects = {}
    for cid, (_, (_, _, w, h), container, style) in boxes.items():
        if container or "text" in style or "edgeLabel" in style:
            continue
        ax, ay = absolute(cid, boxes)
        rects[cid] = (ax, ay, w, h)
    paths = {}
    for cid, attrs, geo, _ in cells:
        src, tgt = attrs.get("source"), attrs.get("target")
        if attrs.get("edge") != "1" or src not in boxes or tgt not in boxes:
            continue
        pts = []
        for end in (src,):
            x, y = absolute(end, boxes)
            pts.append((x + boxes[end][1][2] / 2, y + boxes[end][1][3] / 2))
        arr = geo.find("Array") if geo is not None else None
        if arr is not None:
            # waypoints are absolute when the edge parent is the layer, else relative to the edge parent
            ox, oy = absolute(attrs.get("parent"), boxes)
            pts += [(float(p.get("x", 0)) + ox, float(p.get("y", 0)) + oy) for p in arr.findall("mxPoint")]
        x, y = absolute(tgt, boxes)
        pts.append((x + boxes[tgt][1][2] / 2, y + boxes[tgt][1][3] / 2))
        segs = list(zip(pts, pts[1:]))
        paths[cid] = (src, tgt, segs)
        skip = ancestors(src, boxes) | ancestors(tgt, boxes)
        for rid, r in rects.items():
            if rid not in skip and any(seg_hits_rect(a, b, r) for a, b in segs):
                add("warning", f"edge '{cid}' possibly passes through shape '{rid}'")
    items = list(paths.items())
    for i, (e1, (s1, t1, g1)) in enumerate(items):
        for e2, (s2, t2, g2) in items[i + 1:]:
            if {s1, t1} & {s2, t2}:
                continue
            if any(seg_cross(a, b, c, d) for a, b in g1 for c, d in g2):
                add("warning", f"edges '{e1}' and '{e2}' possibly cross")


def check_page(name, model, findings):
    def add(level, msg):
        findings.append({"page": name, "level": level, "message": msg})

    cells = list(cells_of(model))
    ids = [c[0] for c in cells]
    seen = set()
    for i in ids:
        if i is None:
            add("error", "a cell has no id")
        elif i in seen:
            add("error", f"duplicate id '{i}'")
        seen.add(i)
    if "0" not in seen or "1" not in seen:
        add("error", "cells with id 0 (root) and id 1 (default layer, parent 0) must exist")

    by_id = {c[0]: c for c in cells}
    boxes = {}
    out_edges = {}
    shape_count = 0
    for cid, attrs, geo, label in cells:
        parent = attrs.get("parent")
        if cid not in ("0",) and parent is not None and parent not in by_id:
            add("error", f"cell '{cid}' has parent '{parent}', which does not exist")
        is_v, is_e = attrs.get("vertex") == "1", attrs.get("edge") == "1"
        if is_v and is_e:
            add("error", f"cell '{cid}' is both vertex and edge")
        style = parse_style(attrs.get("style"))
        if is_e:
            for end in ("source", "target"):
                ref = attrs.get(end)
                if ref is not None and ref not in by_id:
                    add("error", f"edge '{cid}' has {end} '{ref}', which does not exist")
            src = attrs.get("source")
            if src:
                out_edges.setdefault(src, []).append((cid, plain(label)))
        if is_v:
            if geo is None or geo.get("width") is None or geo.get("height") is None:
                add("error", f"vertex '{cid}' has no mxGeometry with width and height")
                continue
            if "text" not in style and "edgeLabel" not in style:
                shape_count += 1
            x, y = float(geo.get("x", 0)), float(geo.get("y", 0))
            w, h = float(geo.get("width")), float(geo.get("height"))
            container = any(k in style for k in ("container", "group", "swimlane", "table")) or style.get("container") == "1"
            boxes[cid] = (parent, (x, y, w, h), container, style)
            shape = style.get("shape") or next((k for k in PERIMETERS if k in style), None)
            if shape in PERIMETERS and "perimeter" not in style:
                add("warning", f"shape '{cid}' ({shape}) has no perimeter={PERIMETERS[shape]}, so edges attach to its bounding box")
            if "text" not in style and len(plain(label)) > MAX_LABEL:
                add("warning", f"shape '{cid}' label has {len(plain(label))} characters (more than {MAX_LABEL}): '{plain(label)[:40]}...'")

    items = list(boxes.items())
    for i, (a, (pa, ba, ca, _)) in enumerate(items):
        for b, (pb, bb, cb, _) in items[i + 1:]:
            if pa == pb and not ca and not cb and overlap(ba, bb):
                add("warning", f"shapes '{a}' and '{b}' overlap")

    for cid, (_, _, _, style) in boxes.items():
        if "rhombus" in style or style.get("shape") == "rhombus":
            edges = out_edges.get(cid, [])
            if len(edges) >= 2:
                for eid, lab in edges:
                    if not lab:
                        add("warning", f"decision '{cid}' has an unlabeled branch '{eid}'")

    check_paths(cells, boxes, add)

    if shape_count > MAX_SHAPES:
        add("warning", f"{shape_count} shapes on one page (more than {MAX_SHAPES}); split it into linked pages")


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(argv) >= 2 else 2
    path, as_json = argv[1], "--json" in argv[2:]
    try:
        tree = ET.parse(path)
    except (OSError, ET.ParseError) as e:
        print(f"Error: cannot read '{path}' as XML: {e}. Escape &, <, and > in labels as &amp;, &lt;, &gt;.", file=sys.stderr)
        return 2
    root = tree.getroot()
    findings = []
    if root.tag == "mxGraphModel":
        check_page("(single)", root, findings)
    elif root.tag == "mxfile":
        for n, d in enumerate(root.findall("diagram"), 1):
            name = d.get("name") or f"page {n}"
            model = d.find("mxGraphModel")
            if model is None:
                findings.append({"page": name, "level": "error", "message": "page has no mxGraphModel; it is compressed or empty. Write uncompressed XML"})
                continue
            check_page(name, model, findings)
    else:
        print(f"Error: root element is <{root.tag}>, expected <mxfile> or <mxGraphModel>.", file=sys.stderr)
        return 2

    errors = sum(f["level"] == "error" for f in findings)
    warnings = len(findings) - errors
    if as_json:
        print(json.dumps({"errors": errors, "warnings": warnings, "findings": findings}, indent=1))
    else:
        for f in findings:
            print(f"{f['level']}: [{f['page']}] {f['message']}")
        print(f"{errors} errors, {warnings} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
