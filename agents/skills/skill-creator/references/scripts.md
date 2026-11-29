# Commands and scripts in a skill

Use these rules when a skill tells the agent to run a command or bundles a script.

## One-off commands

If an existing package does the job, call it directly. Do not write a script.

- Pin the version: `uvx ruff@0.8.0 check .`, `npx eslint@9.0.0 --fix .`.
- State the requirement ("Requires Node.js 18+"). Put runtime requirements in the `compatibility` field.
- If the command becomes hard to get right on the first try, move it into a tested script.

## Self-contained scripts

Declare dependencies inside the script, so one command runs it with no install step. For Python, use a PEP 723 block and run it with `uv run scripts/extract.py`:

```python
# /// script
# dependencies = ["beautifulsoup4>=4.12,<5"]
# ///
```

Other options: Deno (`npm:` imports), Bun (versioned imports), Ruby (`bundler/inline`). If the standard library is enough, use it and declare nothing.

List each script in `SKILL.md` with one line about what it does, and give the command to run it.

## Design for an agent

- **No interactive prompts.** The agent cannot answer a TTY prompt, so the script hangs. Take input from flags, environment variables, or stdin. If a required value is missing, exit with an error that shows the correct usage.
- **`--help`.** Give a short description, the flags, and examples. The agent learns the interface from it.
- **Useful errors.** Say what went wrong, what was expected, and what to try: `Error: --format must be one of: json, csv, table. Received: "xml"`.
- **Structured output.** Write JSON, CSV, or TSV to stdout. Write progress and warnings to stderr.
- **Idempotent.** The agent can run a command again. "Create if not exists" is safer than "fail on duplicate".
- **Strict input.** Reject ambiguous input with a clear error. Do not guess.
- **`--dry-run`** for destructive or stateful operations. Require `--force` or `--confirm` for high-risk actions.
- **Distinct exit codes** for different failures, documented in `--help`.
- **Small output.** Agent harnesses often cut tool output after 10–30K characters. Print a summary by default, and add `--offset` or `--output FILE` for more.
