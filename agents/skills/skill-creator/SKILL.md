---
name: skill-creator
description: Create, rewrite, review, or improve an Agent Skill (a folder with a SKILL.md file) by the Agent Skills specification and its best practices. Use when the user asks to make a skill, turn a book, document, workflow, or conversation into a skill, fix a skill that does not trigger or gives bad results, write or tune a skill description, or decide whether a workflow must be a skill or a command. Use it even if the user says "agent instructions as a skill" or "teach the agent to do X every time" without the word SKILL.md. Do not use it to run an existing skill or to edit AGENTS.md or CLAUDE.md.
metadata:
  sources: 'Agent Skills specification and skill-creation guides, https://github.com/agentskills/agentskills'
---

# Skill creator

A skill is a folder with a `SKILL.md` file and optional `scripts/`, `references/`, and `assets/` folders. Agents load a skill in three levels:

1. `name` and `description`: always in context, about 100 tokens.
2. `SKILL.md` body: loaded when the skill activates. Keep it under 500 lines and 5000 tokens.
3. Other files: loaded only when the body tells the agent to read or run them.

Every line of the body competes with the user's task for attention. Write only what the agent does not know.

## Workflow

To make a new skill, copy this checklist into your task list or plan, and mark each step:

- [ ] 1. Get the source material
- [ ] 2. Set the scope
- [ ] 3. Write the frontmatter
- [ ] 4. Write the body
- [ ] 5. Split large content into files
- [ ] 6. Validate
- [ ] 7. Test with a real task
- [ ] 8. Install

To review or fix an existing skill, read the Gotchas section first. Then run the validator (step 6), and check the skill against the rules of steps 3, 4, and 5. Fix each problem, then test (step 7). Skip the other steps.

To add a source, such as an article or a book, to existing skills, use this checklist instead:

- [ ] 1. Read the full text of the source, and the body of each skill whose scope it touches.
- [ ] 2. Assign each idea to the one skill whose scope covers it. If no skill covers an idea, tell the user. Do not widen a skill to fit it.
- [ ] 3. Drop the ideas that the skill already has, and those that the agent follows without help (step 4). A source can add only one line, or nothing.
- [ ] 4. Search the skill for rules that the new ideas contradict or repeat, also in examples, checklists, and gotchas. Merge the repeated ones. If two rules conflict, narrow each one to the case where it applies, but only if the source or the skill states that case. Do not invent one. Otherwise, ask the user which rule wins. If you cannot ask, keep the existing rule, and leave out the new ideas that depend on the rejected one.
- [ ] 5. Write the rules in the section where the agent needs them, and update the parts that depend on them: section numbers, links, the review checklist, and the description if the scope grew.
- [ ] 6. Add the source to `metadata.sources` (step 3), only in the skills that gained or changed a rule from it.
- [ ] 7. Validate (step 6). If the body passes the size limit, split it (step 5).
- [ ] 8. Test with a task that needs the new rules (step 7). In the report, tell the user which existing rules you changed and which ideas you left out.

### 1. Get the source material

A skill made only from general model knowledge gives vague advice ("handle errors appropriately"). Base the skill on specific material:

- A task that the user and the agent completed together: the steps that worked, the corrections the user made, the input and output formats, and the facts the user gave.
- Project artifacts: runbooks, style guides, API specs, schemas, review comments, fixes in the git history, incident reports.
- A book or article that the user supplies. Read the full text. Do not summarize it from memory.

If the user gives no material and the domain is specific, ask for it before you write. If the material is inconsistent, follow the majority pattern and tell the user which choice you made.

### 2. Set the scope

A skill is like a function: one coherent unit of work.

- Too narrow: several skills load for one task and can conflict.
- Too broad: the skill does not activate precisely.

Before you make a new skill, look at the existing skills: the skill list in your context and the skills folders. If one covers part of the scope, extend it. Do not duplicate it. If you cannot change the overlapping skill, narrow the new skill so that the two do not overlap.

Then decide whether the work is a skill or a command. A command is a saved prompt that the user starts by name, for example a slash command.

| Make a skill when | Make a command when |
|---|---|
| The agent must apply the knowledge whenever a matching task comes up, also when the user does not ask for it | The work runs only when the user starts it |
| It holds rules, a style, or domain knowledge | It holds a workflow that acts at once, such as an audit, a report build, or a file update |
| It needs bundled `scripts/`, `references/`, or `assets/` | It fits in one file |
| It must work in several agents | It is for an agent that supports commands |

A task that the user asks for in plain words, such as "prepare interview questions", still needs a skill, because the agent must find the knowledge without a command name. If the agent does not support commands, make a skill.

If both apply, put the knowledge in a skill and keep the command short: the command starts the workflow and loads the skill. Write a command with the same rules as a skill: a precise description, a self-contained body for the agent, and a test with a real task (step 7). Skip the rules for `name`, folders, and the validator, because a command is one file in the format of its agent.

### 3. Write the frontmatter

```yaml
---
name: pdf-processing
description: Extract text and tables from PDF files, fill PDF forms, and merge PDFs. Use when the user works with PDF documents or mentions PDFs, forms, or document extraction, even if they do not say "PDF".
---
```

`name` rules (the validator rejects violations):

- 1–64 characters: `a-z`, `0-9`, and `-`.
- No hyphen at the start or end, and no `--`.
- Same as the folder name.

`description` rules:

- 1–1024 characters. It carries the full burden of activation.
- Say what the skill does and when to use it. Use imperative phrasing: "Use when…", not "This skill does…".
- Describe the user's intent, not the implementation.
- Be pushy. List contexts where the user does not name the domain directly.
- If a close task is out of scope, say which task the skill does not cover. Name the task, not another skill.
- Agents often skip skills for simple one-step tasks. Aim the description at tasks that need special knowledge.

Optional fields. Do not add other top-level fields, because the validator rejects them:

| Field | Use |
|---|---|
| `license` | License name or bundled license file |
| `compatibility` | Max 500 characters. Only for real requirements: product, system packages, network |
| `metadata` | Map of string keys to string values, for example `sources`, `author`, `version` |
| `allowed-tools` | Experimental. Space-separated pre-approved tools, for example `Bash(git:*) Read` |

If the skill comes from a book or an article, record it in `metadata` (for example `metadata.sources`), not in the name. A generic name lets later sources extend the same skill.

Write `sources` as a block string with one source per line, and put the URL in parentheses if there is one. Do not join sources with semicolons, because a long line is hard to read and to diff. If you add a source to a skill that uses one quoted string, convert it to this format:

```yaml
metadata:
  sources: |-
    "Title of the book" by Author (Publisher, 2020)
    "Title of the article" by Author (https://example.com/article)
```

### 4. Write the body

There is no required format. Apply these rules:

- **Add what the agent lacks.** For each line, ask: "Will the agent get this wrong without this line?" If no, delete it. Do not explain what a PDF or HTTP is.
- **Give defaults, not menus.** Name one tool or approach. Mention an alternative only as an escape hatch: "Use pdfplumber. For scanned PDFs, use pdf2image with pytesseract."
- **Teach procedures, not answers.** Write a method that works for the class of tasks, not the answer for one instance. Specific details (formats, constraints, commands) are fine inside the method.
- **Match control to fragility.** If many approaches are valid, describe the goal and explain why. If the operation is fragile or destructive, give the exact command and say "Do not change the command".
- **Explain the why.** "Do X, because Y causes Z" works better than "ALWAYS do X".
- **Make it self-contained.** Any user must be able to copy the skill alone into their agent and workflow, and it must work. Do not mention the setup of the author: personal paths, machine names, or private commands. Do not mention other skills, by name or by job. Each skill must work alone, whether or not other skills are installed.
- **Write for the agent, not a human.** For each line, ask: "Can an agent act on this?" Delete advice that only a person can follow, such as warnings about a design tool, "adjust by eye", or "hire a professional". If the rule still applies to an agent, keep the rule and drop the human framing.
- **Aim for moderate detail.** A short stepwise procedure with one working example beats exhaustive rules. Leave rare edge cases to the agent's judgment.

Use these patterns where they fit:

- **Gotchas section.** This is often the highest-value content: facts that go against reasonable assumptions. Keep gotchas in `SKILL.md`, because the agent cannot know when to load a file for a problem it does not see. When the user corrects the agent, add the correction here.
- **Output template.** If the output has a fixed format, give a template, not a prose description. Put short templates inline and long ones in `assets/`.
- **Checklist.** For multi-step work with dependencies, give a checklist that the agent copies and marks.
- **Validation loop.** Do the work, run a validator (script, reference, or self-check), fix, repeat until it passes.
- **Plan, validate, execute.** For batch or destructive operations, write the plan to a file, validate it against the source of truth, and only then execute.

### 5. Split large content into files

If the body passes about 500 lines, move detail out:

- `references/`: documents that the agent reads when needed. Keep each file on one topic.
- `scripts/`: code that the agent runs. Bundle a script when the agent writes the same logic again on each run.
- `assets/`: templates, images, data files.

Tell the agent **when** to load each file: "If the API returns a non-200 status, read `references/api-errors.md`." Do not write "See references/ for details". Use relative paths from the skill root. Keep references one level deep: `SKILL.md` links to a file, and that file links to nothing more.

If you write a script, read [references/scripts.md](references/scripts.md) first.

### 6. Validate

Run the validator in the `scripts/` folder next to this `SKILL.md`. It applies the rules of the reference validator `skills-ref`, and also reports the description and body length:

```bash
python3 <folder of this skill>/scripts/validate.py path/to/skill
```

If it reports errors, fix them and run it again.

### 7. Test with a real task

Run the skill on a real task in a fresh context: a subagent or a new session. Give it only this:

```
Read the skill at <path>/SKILL.md and follow it to do this task: <realistic user prompt>.
Write output only to <scratch folder>. At the end, report where the skill was unclear,
contradictory, or missing something, or made you waste steps.
```

Read the execution trace, not only the output. Common causes of wasted steps:

- Vague instructions: the agent tries several approaches.
- Instructions that do not apply: the agent follows them anyway.
- Too many options without a default.

Revise the skill with all results, not only the failures. One pass of execute-then-revise gives a large improvement. After each fix, run a new test that targets the fix before you report. An untested fix can break another part of the skill.

For a deeper loop, use the reference files:

- If the skill does not activate when it must, or activates when it must not, read [references/descriptions.md](references/descriptions.md).
- If the user wants measured output quality, or the skill gives inconsistent results, read [references/evals.md](references/evals.md).

### 8. Install

Put the skill folder where the agent discovers skills. Read the documentation of the agent to find the folder, for example `.agents/skills/<name>/` in a project.

If the project or the user has a convention (in `AGENTS.md` or a link script), follow it. After you install the skill, make sure that the agent lists it.

## Gotchas

- The validator rejects unknown top-level frontmatter fields. Put custom data under `metadata`, and give each value as a string, not a list.
- Some agents add their own frontmatter fields, for example `argument-hint` or `disable-model-invocation` in Claude Code. They break the spec. If the skill must work in other agents, remove them and tell the user which feature they lose. Also replace agent-specific syntax in the body, such as `/command` invocations or tool names, with neutral wording.
- Some agents ask permission before they run a command from a skill. A script needs non-interactive input (flags, environment variables, or stdin). An interactive prompt makes the agent hang.
- Script paths in code blocks are relative to the skill root, also inside `references/*.md`.
- "Be pushy" means more contexts of use, not more words. A long description does not activate better. Descriptions grow during tuning, so make sure that the description stays under 1024 characters.
