---
name: audit
description: Scan code for one kind of problem, report the findings in a numbered table, wait for approval, then apply only the approved findings. Use when the user asks for an audit or a sweep of a codebase, folder, branch, or set of changes for one concern, for example performance, dead code, accessibility, error handling, or over-engineering, even if the user does not say "audit" ("find all the places where…", "check the whole repo for…"). The user or a command can supply a fixed audit context. Do not use it for a general review of the current diff or a pull request, or for a fix of one known bug.
---

# Audit

An audit context says what to hunt for and how to report it. This skill says how the audit runs: scan, report, wait for approval, then apply only the approved findings.

## Audit context

| Item | What it defines |
|------|-----------------|
| `Hunt` | What to look for in the scan, and the checks to run on each candidate |
| `Skip` | What the scan must not flag |
| `Groups` | The tag for each group of findings, what each tag covers, and the order of the groups |
| `Columns` | The columns of the report table, with one example row |
| `Close` | The last line of the report, and the line for no findings |
| `Brief` | Extra rules for the briefs of the apply step, including whether a change can alter behavior |
| `Summary` | Extra lines for the final summary |
| `Extra files` | Files to read even when they are outside the scope (optional) |

If the user or a command supplied the context, use it. If an item is missing, stop and tell the user which item is missing.

If nobody supplied the context, build it from the request:

1. Separate the kind of audit from the scope. In "performance audit of src/api", the kind is performance and the scope is `src/api`.
2. If the kind of audit is unclear, ask the user. Do not guess.
3. Write every item for that kind of audit. In `Brief`, state whether a change can alter behavior. A bug fix can alter behavior. A refactor cannot.
4. Print the context with this template, in the item order of the table above.
5. Ask the user to approve the context. You can resolve the scope (phase 1) first to write the context. Do not start the scan (phase 2) before the user answers. If the user asks for a change, change the context and ask again.

```markdown
## Hunt
<what to look for; the check to run on each candidate before you flag it>

## Skip
- <thing not to flag> (<where it belongs instead, if another review covers it>)

## Groups
| Tag | What it covers |
|-----|----------------|
| `<tag>` | <kind of finding> |

## Columns
| # | Where | <problem column> | Fix |
|---|-------|------------------|-----|
| 1.1 | path/file.ext:10-20 | <one-line fact> | <one-line direction> |

## Close
total: <M> findings across <K> groups.
No findings: <one line>

## Brief
- <The change must keep the behavior the same. | The change can alter behavior.>

## Summary
<extra lines, or None>
```

## Phases

Run the phases in order. Do not skip a phase.

1. Resolve the scope.
2. Scan. Do not change any file.
3. Report.
4. Wait for approval.
5. Apply.

### 1. Resolve the scope

Convert the scope text to a list of files:

| Scope text | Files |
|---|---|
| Empty | `git ls-files` |
| A path | The files under that path |
| A path and a file type ("shell scripts in lib/") | The files under that path of that type |
| "branch" | `git diff --name-only <default branch>...HEAD` |
| "uncommitted" | `git diff --name-only HEAD` and `git ls-files --others --exclude-standard` |
| "staged" | `git diff --name-only --cached` |
| A commit range | `git diff --name-only <range>` |

If the scope text fits none of these rules, ask the user what it means. Do not guess.

Remove generated code, build output, vendored dependencies, lockfiles, and deleted files. Add the `Extra files`, if any. Print the resolved scope in one line: the rule that you used and the number of files.

### 2. Scan

Read the files and follow `Hunt`. Do not flag anything in `Skip`.

Before you flag a unit, read its callers and importers, also outside the scope. A unit can look unused or duplicated inside a diff and be used elsewhere.

Note the exact `path:line` and the unit name for each finding. If you cannot make sure that a finding is correct, do not report it. A false finding costs the user more than a missed one.

### 3. Report

Group the findings with the tags in `Groups`. Print only the groups that have findings, in the order that `Groups` states. Inside a group, put the most severe finding first, unless `Groups` states another order. Number the groups 1, 2, 3, and number each finding inside its group: `2.3` is the third finding of the second group.

Use one table for each group, with the heading `## <number>. <tag>` and the columns from `Columns`. Keep each cell to one line. State each problem as a fact and each fix as a direction, not a full plan. Do not invent numbers.

End the report with the `Close` line. If you find nothing, print the no-findings line from `Close` and stop.

Then ask the user which findings to apply. Accept `all`, a list of IDs (`1.1 2.3`), a group number (`2`), or `none`.

### 4. Wait for approval

Stop after the question. Do not change any file before the user answers.

- If the user picks a subset, apply only that subset.
- If the user asks to change a finding, change it and ask again.
- If the user answers `none`, stop.

### 5. Apply

Give each approved group to one subagent. The subagent does not see the audit context, so each brief must stand alone:

- The tag and what it means.
- The approved findings, with every table cell of each finding.
- Change only the listed findings. Do not widen the scope. Report new problems as new findings.
- If a finding is wrong or unsafe, skip it and say why.
- Follow the existing style of the repo.
- Do not commit.
- The rules from `Brief`.
- Return a summary of the changed files.

If two groups touch the same file, run their subagents one after the other. Run the other subagents at the same time.

After all subagents finish, run `git diff --stat`. Then print this summary:

- The applied findings.
- The skipped findings, with the reason.
- The new findings that the subagents reported.
- The lines from `Summary`.

Do not commit, also if other instructions say to commit after each change. An audit reports and applies. The user reviews the diff and decides when to commit.

## Gotchas

- If your agent cannot start subagents, apply the groups yourself, one group at a time, with the same brief rules.
- The report is a snapshot. If the repo changed after the report, scan again before you apply.
