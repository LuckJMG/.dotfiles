---
description: Update AGENTS.md so that it holds only the context that an agent cannot get from the code, and fix stale facts. Optional path argument.
allowed-tools: Read, Grep, Glob, Edit, Write, Bash(git:*), Bash(ls:*)
---

Update the AGENTS.md file. Keep only the facts that an agent cannot find with a quick read of the repository, and make each fact match the current code.

Target: $ARGUMENTS

If the target is empty, use `AGENTS.md` in the repository root. If the file does not exist, create it with the same rules.

## Read

1. Read the target file.
2. Read `CLAUDE.md`, `GEMINI.md`, and `README.md` if they exist. They can hold facts that belong in AGENTS.md.
3. Read the repository layout and, if they exist, the manifests, the build files, and the CI configuration.
4. Read `git log --oneline -50`. Look for fixes that show a trap, and for changes that make a fact stale.

## Test each fact

For each fact in the file, ask: "Can an agent find this in two minutes with a directory listing, a search, or one file read?"

- If yes, delete the fact.
- If no, keep the fact.
- If the code contradicts the fact, fix the fact or delete it. A stale fact is worse than no fact, because the agent trusts it.

Keep these:

- Architecture that the code does not show: why a boundary exists, how parts talk across processes or repositories, which part owns which data.
- Invariants and decisions: rules that the code obeys but does not state, and the reason for each rule.
- External context: submodules and their upstream, services, deploy targets, manual install steps, and the names of required credentials. Never write a credential value.
- Non-default commands: build, test, lint, or run commands with required flags, a required order, or a required environment.
- Traps: stale docs, hardcoded values, generated files, files that must not be edited, and commands that destroy data.
- Conventions that no linter enforces and that differ from the language default.

Delete these:

- Directory trees and file lists that `ls` shows.
- Descriptions of a file that its name or its first lines show.
- Generic advice, such as "write clean code" or "add tests".
- Language or framework defaults, such as `npm install` in a Node project.
- Copies of README content with no value for an agent.
- Rules that the global agent instructions in your context already give.

Add a fact only if it passes the same test and you found it in the code or the git history.

## Write

- Use the shortest form that keeps the fact. Prefer one line per fact.
- Group facts under short headings. Use only the headings that have facts.
- Put commands in code blocks.
- Do not change the meaning of a rule that the user wrote. If you are not sure that a rule is still true, keep it and list it in the report.

## Report

After the edit, show:

1. `git diff --stat` for the target, or its line count if the file is new.
2. The deleted facts, each with its reason in five words or fewer.
3. The added or fixed facts, each with its source.
4. The facts that you are not sure of.
