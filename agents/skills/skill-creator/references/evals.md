# Evaluate output quality

Use this procedure when the user wants to measure whether a skill improves results, or when results are inconsistent.

## 1. Write test cases

Put them in `evals/evals.json` in the skill folder:

```json
{
  "skill_name": "csv-analyzer",
  "evals": [
    {
      "id": 1,
      "prompt": "I have monthly sales in data/sales_2025.csv. Find the top 3 months by revenue and make a bar chart.",
      "expected_output": "A bar chart of the top 3 months by revenue, with labeled axes.",
      "files": ["evals/files/sales_2025.csv"]
    }
  ]
}
```

- Start with 2–3 cases. Add more after the first results.
- Vary the phrasing and the detail. Include at least one edge case: bad input, an unusual request, or an ambiguous instruction.
- Do not write assertions yet.

## 2. Run with and without the skill

Run each case twice, each time in a fresh context (a subagent or a new session):

- `with_skill/`: give the skill path, the prompt, the input files, and the output folder.
- `without_skill/`: the same, without the skill. To improve an existing skill, copy the old version first (`cp -r <skill> <workspace>/skill-snapshot/`) and use it as the baseline in `old_skill/`.

Keep results outside the skill folder:

```
<skill>-workspace/iteration-1/eval-<name>/with_skill/{outputs/,timing.json,grading.json}
<skill>-workspace/iteration-1/eval-<name>/without_skill/...
<skill>-workspace/iteration-1/benchmark.json
```

Record `total_tokens` and `duration_ms` of each run in `timing.json`. Take these values from the agent harness, for example a subagent completion notice or a usage log. Save them at once, because the harness often does not keep them.

## 3. Add assertions and grade

After the first run, add `assertions` to each case. Good assertions are specific and can be checked: "Both axes are labeled", "The output is valid JSON". Do not write vague ones ("The output is good") or brittle ones (an exact phrase).

Grade each assertion as pass or fail, with evidence that quotes the output. Use a script for mechanical checks and an LLM for the rest. Give no benefit of the doubt: a section titled "Summary" with one vague sentence fails "includes a summary".

## 4. Compare

Put the mean pass rate, time, and tokens for each configuration in `benchmark.json`, with the difference. Then look at each assertion:

- It passes in both configurations: delete it. It does not measure the skill.
- It fails in both: the assertion or the case is broken. Fix it.
- It passes only with the skill: this is the value of the skill. Find which instruction causes it.
- Results change between runs: the instruction is ambiguous. Add an example or a clearer rule.
- One run takes much more time: read its trace.

Ask the user to review the outputs and give specific feedback per case. "The months are in alphabetical order" is useful. "Looks bad" is not.

## 5. Revise and repeat

Give the failed assertions, the user feedback, the traces, and the current `SKILL.md` to the revision step. When you revise:

- Fix the general cause. Do not add a patch for one test prompt.
- Delete instructions that cause wasted work. If the pass rate stops improving when you add rules, remove rules.
- Explain the why of each instruction.
- If each run writes the same helper code, bundle it in `scripts/`.

Run all cases again in `iteration-<N+1>/`. Stop when the feedback is empty or the results stop improving.
