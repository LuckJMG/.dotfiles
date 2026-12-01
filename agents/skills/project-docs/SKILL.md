---
name: project-docs
description: Write or update project documentation with the templates and practices of The Good Docs Project. Use when the user asks for a README, how-to, tutorial, concept, reference, API reference, API getting started, quickstart, installation guide, troubleshooting, runbook, changelog, release notes, glossary, terminology system, contributing guide, code of conduct or its response plan and records, bug report template, contact support page, team page, style guide, SDK overview, user personas, or other project docs. Also use when the user says "Good Docs", "TGDP", or "docs template".
metadata:
  sources: 'The Good Docs Project templates (https://gitlab.com/tgdp/templates)'
---

# Project docs

This skill writes project docs from the templates of The Good Docs Project (TGDP). The templates are in the `templates/` folder next to this file.

If `templates/` is missing or empty, clone the templates into it:

```sh
git clone --depth 1 https://gitlab.com/tgdp/templates <folder of this skill>/templates
```

If the clone fails, tell the user that the skill needs the templates from `https://gitlab.com/tgdp/templates`, and stop.

## Files for each doc type

Each doc type has a folder in `templates/`. The folder name is the `name` in lowercase with hyphens, for example `templates/how-to/` or `templates/code-of-conduct-incident-record/`. The file `templates/index.json` lists each doc type with its `name`, `summary`, and `files`. The file names are relative to the folder of the type. The `files` object can contain these keys:

| Key | Use |
|-----|-----|
| `template` | The structure of the doc. Placeholders are in `{curly brackets}`. |
| `guide` | How to fill in each section of the template. |
| `process` | How to research, write, and maintain this doc type. |
| `resources` | External links. Read only if the guide does not answer a question. |
| `example` | A link to a completed doc. If you have network access, fetch it and use it as a model for depth and tone. Otherwise skip it. |

## Procedure

1. Read `templates/index.json`. Find the doc type that matches the request.
2. If no type matches, or more than one type matches, ask the user. The guides explain the differences, for example between a how-to and a tutorial.
3. Read the `guide` file of the type from start to end.
4. If the type has a `process` file or an `example` file, read it.
5. Read the project: code, existing docs, build files, and git history. Collect the facts for each section.
6. If a fact is not in the project, ask the user. Do not invent versions, commands, URLs, names, licenses, or support contacts. If you cannot ask, leave the fact out and list each missing fact in your reply.
7. Ask the user where to write the doc, unless the project already has a clear place. For example, a README goes at the repository root as `README.md`.
8. Copy the structure of the `template` file. Keep the order of its sections.
9. Replace each `{placeholder}` with project text. Delete optional sections that do not apply.
10. Delete the instruction blockquote at the top of the template.
11. Apply the writing rules in the next section.
12. Make sure that no `{placeholder}` text stays in the doc. Do not count braces in code blocks.

If the user asks to update an existing doc, compare it to the template and the guide. Report the missing sections and the deviations, and then edit.

## Writing rules

The guide of the doc type sets the sections and their content. The writing style sets the wording.

1. If the user or the project configures a writing style, use that style. Examples are a style rule in the agent instructions, or a style guide or Vale configuration in the project. If the project has a linter configuration, run the linter on the doc.
2. If no style is configured, use the TGDP rules:
   - Read `templates/writing-tips.md` before you write. It covers language, procedural steps, page structure, titles, and filenames.
   - Use these sections of `templates/STYLE-GUIDE.md`: "Write for the audience", "Be consistent", "Abbreviations", "Plain language", "Capitalize consistently", "Information organization", "Links", "Lists", "Parallel phrasing", "Tables", and "Notes". The other sections are for TGDP template authors. Ignore them.

## Gotchas

- The checklists in `STYLE-GUIDE.md` mention merge requests and reviewers. They are for TGDP contributors. Use only the checks on the text.
- `writing-tips.md` recommends screenshots. Add an image only if the user gives it or the project already has it. Do not describe a screenshot that does not exist.
- Template boilerplate is generic, for example "This guide explains how to". Replace it with text about the project, or delete it. The configured writing style also overrides the wording of the boilerplate.
