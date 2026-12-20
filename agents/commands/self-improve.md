---
description: Read the past T3 Code conversations, find what the user tells agents again and again or calls key to the workflow, propose changes to the global AGENTS.md, skills, and commands, then apply the approved ones. Optional argument: "all" or an ISO date.
allowed-tools: Read, Grep, Glob, Edit, Write, Bash, Agent, Skill
---

Find the instructions, corrections, and preferences that the user gives agents in T3 Code. Turn them into changes to the shared agent configuration in `~/.dotfiles/agents`.

Input: $ARGUMENTS

## Range

The file `~/.local/state/self-improve/last-run` holds the ISO time of the last run.

| Input | Range |
|---|---|
| Empty | The messages after the time in `last-run`. If the file does not exist, all messages. |
| `all` | All messages. |
| An ISO date or time | The messages after that time. |

If the input fits no row, ask the user what it means.

## 1. Export

1. Record the start time with `date -u +%Y-%m-%dT%H:%M:%S.000Z`.
2. Run `python3 ~/.dotfiles/lib/t3-user-messages.py <scratch dir>/self-improve --since <time>`. For all messages, do not give `--since`.
3. The script prints the number of threads and the path of each batch file. If it finds 0 threads, tell the user that no new conversations exist and stop.

Each batch holds whole threads. Each user message comes after the last 400 characters of the agent reply before it.

## 2. Read the current configuration

Read these files, so that each proposal compares to what exists:

- `~/.dotfiles/agents/AGENTS.md`, the global instructions of every agent on this machine.
- The `name` and `description` of each `~/.dotfiles/agents/skills/*/SKILL.md`.
- The `description` of each `~/.dotfiles/agents/commands/*.md`.

Read the full text of a skill or a command only when a finding is about it.

## 3. Analyze

Give each batch file to one subagent. Run the subagents at the same time. Each brief must stand alone and contain:

- The path of the batch file and its format.
- The text of AGENTS.md and the list of skills and commands with their descriptions.
- The hunt list and the skip list below.
- The return format below.

Hunt list. Find each of these:

1. Corrections. The user tells the agent that its work or its behavior is wrong, or repeats an instruction that the agent did not obey.
2. Standing instructions. The user states a rule for the future, for example "always", "never", "from now on", "siempre", "nunca", "de ahora en adelante", or "next time".
3. Preferences that the user states once but calls important, or that change how all agents must work.
4. Manual workflows. The user asks for the same sequence of steps in two or more threads. A sequence can become a command or a skill.
5. Gaps. The user explains domain knowledge, a tool, or a convention that no skill covers, and the agent needed it.
6. Failures of an existing rule. An agent did not obey a rule that AGENTS.md, a skill, or a command already states. The fix is often a clearer rule, a better skill description, or a hook.

Skip list. Do not report these:

- The content of an answer, for example a recipe or a bug cause, unless it shows how the user wants agents to work.
- Instructions that apply to only one task and have no future use.
- Instructions that the agent obeyed and that the configuration already states.
- Messages in threads that ran `/self-improve`.

Return format. Give one item for each finding:

- Kind: the number from the hunt list.
- Statement: the rule or the need, in one sentence.
- Evidence: up to three short quotes in the language of the user, each with its thread id and time.
- Threads: the number of different threads that show it.
- Covered by: the file that already covers it, or "none".

## 4. Merge

1. Merge the items of all subagents that state the same rule or need. Add their thread counts.
2. Keep an item if it occurs in two or more threads. Also keep a single item of kind 2, 3, or 6.
3. For each item that names a file in "Covered by", read that file. If the file states the rule and the agents obeyed it, drop the item. If the agents did not obey it, keep the item as kind 6.
4. Choose one target for each item:

| Tag | Target |
|---|---|
| `agents-md` | A new or changed rule in `agents/AGENTS.md` |
| `skill-fix` | A change to the body or the description of an existing skill |
| `command-fix` | A change to an existing command |
| `new-skill` | Knowledge or a method that agents must load on demand |
| `new-command` | A fixed sequence of steps that the user starts by name |
| `harness` | A hook, a permission, or a setting, because a written rule cannot force the behavior |

A rule for every task goes in AGENTS.md. A rule for one kind of task goes in the skill of that task. A behavior that must happen every time, without exceptions, goes in `harness`.

## 5. Report

Print one table for each tag, in the order of the tag table. Print only the tags that have items. Number the groups 1, 2, 3, and number each item in its group, for example `2.3`. In a group, put the item with the most threads first.

```
## 1. agents-md

| # | Target | Evidence | Proposal |
|---|--------|----------|----------|
| 1.1 | agents/AGENTS.md, Git | 4 threads: "no hagas push", "solo commit" | Add: "Push only when I ask." |
```

Keep each cell to one line. Write the Proposal as the exact rule text or a one-line direction. Do not invent a count or a quote.

End with `total: <M> items across <K> groups.` If you find nothing, print `No new patterns.` and go to step 6.

## 6. Save the range

Write the start time from step 1 to `~/.local/state/self-improve/last-run`. Create the directory if it does not exist. Do this also if the user approves no item, because the user reviewed these messages.

## 7. Wait for approval

Ask which items to apply. Accept `all`, a list of IDs (`1.1 2.3`), a group number, or `none`. Do not change a file before the user answers. If the user asks to change an item, change it and ask again.

## 8. Apply

Apply each approved item:

- `agents-md`: edit `~/.dotfiles/agents/AGENTS.md`. Keep its style and its sections. This file controls every agent in every project, so change only the approved text.
- `skill-fix` and `new-skill`: load the `skill-creator` skill and follow it. After each change, test the skill with a subagent on a realistic prompt.
- `command-fix` and `new-command`: copy the frontmatter and the structure of the existing commands in `~/.dotfiles/agents/commands`.
- `harness`: load the `update-config` skill and follow it.

After you add a skill or a command, run `sh ~/.dotfiles/lib/link-agents.sh`.

Commit each approved item as one commit. Follow the commit conventions in `git log`. Do not push.

Then print the applied items, the skipped items with the reason, and the commit hashes.
