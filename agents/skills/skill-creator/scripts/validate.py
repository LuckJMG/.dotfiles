#!/usr/bin/env python3
# /// script
# dependencies = ["pyyaml"]
# ///
"""Validate an Agent Skill folder against the Agent Skills specification.

Usage: validate.py SKILL_DIR [SKILL_DIR ...]
       validate.py --self-test

Rules follow skills-ref (https://github.com/agentskills/agentskills/tree/main/skills-ref).
Prints one problem per line. Exit code 0 = valid, 1 = problems found, 2 = bad usage.
"""
import re
import sys
import unicodedata
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("Error: PyYAML is missing. Run 'uv run scripts/validate.py ...' or 'pip install pyyaml'.")

ALLOWED = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
MAX_BODY_LINES = 500


def check(text, dir_name):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n?(.*)", text, re.S)
    if not m:
        return ["SKILL.md must start with YAML frontmatter between '---' lines"], ""
    try:
        fm = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        return [f"Invalid YAML in frontmatter: {e}"], ""
    if not isinstance(fm, dict):
        return ["Frontmatter must be a YAML mapping"], ""

    problems = [f"Unknown field '{k}'. Allowed: {sorted(ALLOWED)}. Put custom data under 'metadata'."
                for k in fm if k not in ALLOWED]

    name = fm.get("name")
    if not isinstance(name, str) or not name.strip():
        problems.append("Missing or empty field: name")
    else:
        name = unicodedata.normalize("NFKC", name.strip())
        if len(name) > 64:
            problems.append(f"name has {len(name)} characters. Max 64.")
        if name != name.lower():
            problems.append(f"name '{name}' must be lowercase")
        if name.startswith("-") or name.endswith("-"):
            problems.append("name must not start or end with '-'")
        if "--" in name:
            problems.append("name must not contain '--'")
        if not all(c.isalnum() or c == "-" for c in name):
            problems.append(f"name '{name}' allows only letters, digits, and '-'")
        if dir_name is not None and unicodedata.normalize("NFKC", dir_name) != name:
            problems.append(f"Folder name '{dir_name}' must match name '{name}'")

    desc = fm.get("description")
    if not isinstance(desc, str) or not desc.strip():
        problems.append("Missing or empty field: description")
    elif len(desc) > 1024:
        problems.append(f"description has {len(desc)} characters. Max 1024.")

    comp = fm.get("compatibility")
    if comp is not None and (not isinstance(comp, str) or len(comp) > 500):
        problems.append("compatibility must be a string of max 500 characters")

    meta = fm.get("metadata")
    if meta is not None:
        if not isinstance(meta, dict):
            problems.append("metadata must be a mapping")
        else:
            problems += [f"metadata.{k} must be a string, not {type(v).__name__}"
                         for k, v in meta.items() if not isinstance(v, str)]

    lines = m.group(2).count("\n") + 1
    if lines > MAX_BODY_LINES:
        problems.append(f"Body has {lines} lines. Keep it under {MAX_BODY_LINES}; move detail to references/.")
    desc_len = len(desc) if isinstance(desc, str) else 0
    return problems, f"description {desc_len}/1024 characters, body {lines}/{MAX_BODY_LINES} lines"


def self_test():
    ok = "---\nname: my-skill\ndescription: Do X. Use when Y.\nmetadata:\n  sources: a book\n---\nBody\n"
    assert check(ok, "my-skill")[0] == [], check(ok, "my-skill")
    assert any("Folder" in p for p in check(ok, "other")[0])
    assert any("--" in p for p in check(ok.replace("my-skill", "my--skill"), "my--skill")[0])
    assert any("lowercase" in p for p in check(ok.replace("my-skill", "My-skill"), "My-skill")[0])
    assert any("Unknown field 'sources'" in p for p in check(ok.replace("metadata:\n  ", ""), "my-skill")[0])
    assert any("must be a string" in p for p in check(ok.replace("a book", "[a, b]"), "my-skill")[0])
    assert any("description" in p for p in check(ok.replace("Do X. Use when Y.", "x" * 1025), "my-skill")[0])
    assert any("Body has" in p for p in check(ok + "line\n" * 600, "my-skill")[0])
    assert check("no frontmatter", "x")[0] != []
    print("self-test passed")


def main(args):
    if args == ["--self-test"]:
        return self_test()
    if not args or "-h" in args or "--help" in args:
        print(__doc__.strip())
        sys.exit(0 if args else 2)
    failed = False
    for arg in args:
        path = Path(arg)
        skill_md = path / "SKILL.md" if path.is_dir() else path
        if not skill_md.is_file():
            print(f"{arg}: SKILL.md not found")
            failed = True
            continue
        problems, info = check(skill_md.read_text(encoding="utf-8"), skill_md.resolve().parent.name)
        for p in problems:
            print(f"{arg}: {p}")
        if not problems:
            print(f"{arg}: valid ({info})")
        failed |= bool(problems)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
