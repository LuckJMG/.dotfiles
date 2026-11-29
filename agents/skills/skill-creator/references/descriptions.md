# Tune a description for activation

Use this procedure when a skill does not activate when it must, or activates when it must not.

## 1. Write eval queries

Write about 20 realistic prompts in `eval_queries.json`. Do not put this file in the skill folder.

```json
[
  { "query": "I've got a spreadsheet in ~/data/q4_results.xlsx with revenue in col C — can you add a profit margin column?", "should_trigger": true },
  { "query": "whats the quickest way to convert this json file to yaml", "should_trigger": false }
]
```

- 8–10 should-trigger queries. Vary the phrasing (formal, casual, typos), the explicitness (names the domain or only describes the need), the detail, and the number of steps. The most useful ones need the skill but do not name its domain.
- 8–10 should-not-trigger queries. Use near-misses: queries that share keywords with the skill but need something else. "Write a fibonacci function" tests nothing.
- Make them real: file paths, personal context ("my manager asked…"), column names, abbreviations.

## 2. Split the set

Shuffle once and keep the split fixed for all iterations:

- Train (about 60%): use its failures to guide changes.
- Validation (about 40%): use it only to measure. Do not look at its failures when you revise.

Keep the same ratio of positive and negative queries in both sets.

## 3. Measure

Run each query 3 times in a fresh session and record whether the agent loaded the skill. Trigger rate = runs with activation / runs. A should-trigger query passes if the rate is above 0.5. A should-not-trigger query passes if the rate is below 0.5.

For Claude Code, this check detects activation. Replace it for other agents:

```bash
claude -p "$query" --output-format json 2>/dev/null \
  | jq -e --arg skill "$SKILL_NAME" \
    'any(.messages[].content[]; .type == "tool_use" and .name == "Skill" and .input.skill == $skill)' >/dev/null
```

Run it in a loop over the queries in a script. 20 queries × 3 runs = 60 runs, so ask the user before you start them.

## 4. Revise

- Should-trigger failures: the description is too narrow. Add the general context where the skill helps.
- Should-not-trigger failures: the description is too broad. Say what the skill does not do, or where the boundary with a neighbor skill is.
- Do not copy keywords from failed queries. Find the general category that they belong to. Copied keywords overfit.
- If several revisions do not help, try a different structure for the description, not small edits.
- Make sure that the description stays under 1024 characters.

## 5. Choose

Repeat steps 3–4 until all train queries pass or the results stop improving. About five iterations is usually enough. Choose the iteration with the best validation pass rate. It is not always the last one. If nothing improves, the queries can be the problem: too easy, too hard, or labeled wrong.

At the end, write 5–10 new queries that were never part of the tuning, and run them as a final check.
