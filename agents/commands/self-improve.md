---
description: Read the past T3 Code conversations, find what the user tells agents again and again or calls key to the workflow, propose changes to the global AGENTS.md, skills, and commands, then apply the approved ones. Optional argument: "all" or an ISO date.
allowed-tools: Read, Grep, Glob, Edit, Write, Bash, Agent, Skill
---

Find the instructions, corrections, and preferences that the user gives agents in T3 Code. Turn them into changes to the shared agent configuration in `~/.dotfiles/agents`.

Input: $ARGUMENTS

## Range

The file `~/.local/state/self-improve/last-run` holds the ISO time of the last run. The file `~/.local/state/self-improve/rejected` holds the items that the user rejected, one per line.

| Input | Range |
|---|---|
| Empty | The messages after the time in `last-run`. If the file does not exist, all messages. |
| `all` | All messages. |
| An ISO date or time | The messages after that time. |

If the input fits no row, ask the user what it means.

## 1. Export

1. Use the scratchpad directory of the session as `<scratch dir>`. If you have none, use `mktemp -d`.
2. Record the start time with `date -u +%Y-%m-%dT%H:%M:%S.000Z`.
3. Run `python3 ~/.dotfiles/lib/t3-user-messages.py <scratch dir>/self-improve --since <range start>`. The range start is the time from the Range table. For all messages, do not give `--since`.
4. The script prints the number of threads and the path of each batch file. If it finds 0 threads, tell the user that no new conversations exist. Stop, and do not do the other steps.

Each batch holds whole threads. A thread starts with `=== <project> / <title> (<thread id>)`. A user message starts with `--- user <time>:`. Before it, `--- agent (end): ...` gives the last 400 characters of the agent reply.

## 2. Read the current configuration

Read these files, so that each proposal compares to what exists:

- `~/.dotfiles/agents/AGENTS.md`, the global instructions of every agent on this machine.
- The `name` and `description` of each `~/.dotfiles/agents/skills/*/SKILL.md`.
- The `description` of each `~/.dotfiles/agents/commands/*.md`.
- `~/.local/state/self-improve/rejected`, if it exists.
- The memory files with `type: feedback` in `~/.claude/projects/*/memory/` that changed after the range start: `find ~/.claude/projects/*/memory -name '*.md' -newermt "$(date -d '<range start>' '+%Y-%m-%d %H:%M:%S')"`. For all messages, read all of them. Each holds a rule that the user gave in one project. If the rule names no file, tool, or convention of its project, it is a candidate for the shared configuration. Step 4 chooses its target.

Read the full text of a skill or a command only when a finding is about it.

## 3. Analyze

If the export gives one batch, analyze it yourself with the lists below. Otherwise, give each batch file to one subagent. Run the subagents at the same time. Each brief must stand alone and contain:

- The path of the batch file and its format.
- The text of AGENTS.md, the list of skills and commands with their descriptions, and the feedback memories.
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
- Rules for one project only, such as its build or its citation style. They belong in the AGENTS.md of that project.
- Instructions that the agent obeyed and that the configuration already states.
- A question that the user asks the agent and did not decide yet, for example in a thread that is still open.
- Threads that start with the `/self-improve` command. A thread that discusses the command is not skipped.

Return format. Give one item for each finding:

- Kind: the numbers from the hunt list that apply.
- Statement: the rule or the need, in one sentence.
- Evidence: up to three short quotes in the language of the user, each with its thread id and time.
- Threads: the number of different threads that show it.
- Times: the number of user messages that show it.
- Covered by: the file that already covers it, or "none".

## 4. Merge

1. Merge the items of all subagents that state the same rule or need. Add their thread counts, and count a thread that shows two merged items once.
2. Count a feedback memory as one thread, with `memory: <project>/<file>` as its evidence. Give it kind 2. If a thread in the batch states the same rule on the UTC day of the file mtime, count the two as one thread. Keep an item only if one of these is true:
   - It occurs in two or more threads.
   - The user states it as a rule for all future work (kind 2).
   - The user asks for a change to the agent configuration, such as "add this skill", and the change is not in `~/.dotfiles/agents`.

   Repeats in one thread are usually fixes for one task. They do not keep an item alone.
3. Drop an item that matches a line in `rejected`, unless a thread after the date of that line shows it again.
4. For each item that names a file in "Covered by", read that file. If the file states the rule and the agents obeyed it, drop the item. If the agents did not obey it, keep the item as kind 6. If the file states the opposite rule, keep the item, and make the Proposal change that rule.
5. The user often asks for a fix in the same thread, and the agent applies it. Run `git -C ~/.dotfiles log --oneline --since=<range start> -- agents` once. For all messages, drop `--since`. Match each item about a file to the commit subjects first. Read or grep the file only if no subject matches. If the fix is there, drop the item. If only part of the fix is there, keep the rest as the item.
6. Choose one target for each item:

| Tag | Target |
|---|---|
| `agents-md` | A new or changed rule in `agents/AGENTS.md` |
| `skill-fix` | A change to the body or the description of an existing skill |
| `command-fix` | A change to an existing command |
| `new-skill` | Knowledge or a method that agents must load on demand |
| `new-command` | A fixed sequence of steps that the user starts by name |
| `harness` | A hook, a permission, or a setting, because a written rule cannot force the behavior |

A rule for every task goes in AGENTS.md. A rule for one kind of task goes in the skill of that task. A behavior that must happen every time, without exceptions, goes in `harness`.

7. Cut the noise. The configuration must stay short and hold only what changes the result of many tasks. A detail of one task, one screen, or one document is noise.
   - Merge related items into one rule before the cap, even if step 4.1 kept them apart. For example, "answer a question and change nothing" and "change only what I ask" become one rule about scope. Count a thread that shows both once. Prefer a change to an existing rule over a new rule.
   - Drop an item if an agent that follows the current configuration would rarely make the mistake again.
   - Keep at most 3 `agents-md` items and at most 10 items in total. Keep the items with the most threads, then the most times. Drop the rest with the reason "Below the cut".

## 5. Report

The examples below are in English. Write all the report text in the language of the user, also the headings, every column name, the directions, and the total line. For example, in Spanish write "Propuesta", not "Proposal". Keep the tag names in English. Keep the quoted rule text of a Proposal in the language of its target file.

Print one table for each tag, in the order of the tag table. Print only the tags that have items. Number the printed groups 1, 2, 3 in that order, and number each item in its group, for example `2.3`. In a group, put the item with the most threads first, then the item with the most times. Keep a tie in any order. In each group heading, give the tag and what it changes, in a few words.

In the Why column, write each kind of the item as a word, not a number. Separate two or more kinds with commas:

| Kind | Word |
|---|---|
| 1 | correction |
| 2 | standing rule |
| 3 | preference |
| 4 | repeated workflow |
| 5 | gap |
| 6 | rule not obeyed |

```
## 1. agents-md: rules in the global AGENTS.md

| # | Proposal | Where | Why | Seen in | Evidence |
|---|----------|-------|-----|---------|----------|
| 1.1 | Add: "Push only when I ask." | AGENTS.md, Git | rule not obeyed | 4 threads | "no hagas push" (3f2a91c0) |
| 1.2 | Add: "Name a project instruction file AGENTS.md." | AGENTS.md, Work | standing rule | 1 thread, 2 times | "/init make an AGENTS.md" (3d9e7665) |
```

Keep each cell to one line. Write the Proposal as the exact rule text or a one-line direction. In Where, give the file and its section, or the path of a new file. In Seen in, give the threads, and the times only if they are more than the threads. In Evidence, give the clearest quote and its thread id, or the memory path. Do not invent a count or a quote.

End the items with one line that gives the number of items and groups, for example `total: 5 items across 3 groups.`

Then print a section for the items that step 4 dropped. Start it with one sentence: these findings are not proposed, and the user can apply one by its ID. Number the items `D1`, `D2`, and so on, across the whole section. Put them in one table for each reason, and print only the tables that have items:

| Reason | Detail column |
|---|---|
| Already in the configuration | The file and the section that state it |
| Already fixed or removed in a commit | The commit hash |
| Older than the rule that fixes it | The commit hash of the rule |
| Rejected before | The date of the line in `rejected` |
| Below the cut | The number of threads |
| Other | The reason in a few words |

```
### Already fixed or removed in a commit

| # | Finding | Commit |
|---|---------|--------|
| D1 | No arrows on chart labels | d60e6aa |
```

Keep each Finding to a few words. Name the Detail column by its content, for example "Commit". Do not list the findings of the skip list. Do not list the items that the keep rule of step 4.2 dropped, or the items below the cut that occur in only one thread. End the section with one line that gives their number, for example "Also dropped: 8 findings from one thread each."

If no item is kept, print `No new patterns.` in the language of the user, then the section of dropped items if it has any.

## 6. Save the range

Write the start time from step 1 to `~/.local/state/self-improve/last-run`. Create the directory if it does not exist. Do this also if the user approves no item, because the user reviewed these messages.

## 7. Wait for approval

Ask which items to apply. Accept `all`, a list of IDs (`1.1 2.3 D4`), a group number, or `none`. A dropped item that the user picks becomes an item, and you choose its tag. Do not change a file before the user answers. Append each item that the user does not approve to `~/.local/state/self-improve/rejected` as `<date> <statement>`, so that later runs do not propose it again. If the user asks to change an item, change it and ask again.

## 8. Apply

Apply each approved item:

- `agents-md`: edit `~/.dotfiles/agents/AGENTS.md`. Keep its style and its sections. This file controls every agent in every project, so change only the approved text.
- `skill-fix` and `new-skill`: load the `skill-creator` skill and follow it. After each change, test the skill with a subagent on a realistic prompt.
- `command-fix` and `new-command`: copy the frontmatter and the structure of the existing commands in `~/.dotfiles/agents/commands`.
- `harness`: load the `update-config` skill and follow it.

After you add a skill or a command, run `sh ~/.dotfiles/lib/link-agents.sh`.

Commit each approved item as one commit. Follow the commit conventions in `git log`. Do not push.

Then print the applied items, the skipped items with the reason, and the commit hashes.

## Gotchas

- A subagent counts threads only in its own batch. The real count is the sum after the merge.
- For a kind 6 item, the batch rarely shows why the agent did not obey the rule. Do not invent a cause. If the rule failed in two or more threads and a hook or a setting can force the behavior, propose `harness`. Otherwise, propose a clearer rule.
- The agent reply in a batch is only its last 400 characters. If the reply breaks a rule, count it as evidence. If the reply does not show it, use the next user message.
- Answers to the question tool of the agent appear as user messages: the question, then the chosen option. They are decisions for one task. Report them only if the same choice recurs.
- A rule that exists only in a memory file is not covered. Memory loads only in its own project.
- If you cannot start subagents, analyze the batches yourself, one at a time, with the same hunt list and skip list.
