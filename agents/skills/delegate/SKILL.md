---
name: delegate
description: Split work across subagents so that the main agent plans and reviews while cheaper, faster subagents do the bulk work, in parallel where possible, and choose the model and effort for each subagent. Use before you start a subagent, when a task has several independent parts, when a task is large enough to fill your context, and when a subagent result misses the mark or gives more than you need. Works with any model provider.
metadata:
  sources: 'Anthropic guides on choosing a Claude model and effort level (claude.com, platform.claude.com, academy.claude.com)'
---

# Delegate

The main agent orchestrates: it plans, writes briefs, and reviews. Subagents do the bulk work. Most tokens then bill at a lower rate, independent parts run at the same time, and the context of the main agent stays free for decisions.

## Procedure

1. **Split the task** into bounded units. Each unit has a clear input, a clear output, and a clear "done". Read only enough to make the split. The subagents do the detailed reading.
2. **Keep in the main agent** the work that needs the whole picture: the plan, decisions between options, and the final review.
3. **Order the units.** Start independent units at the same time. Start a dependent unit only after the unit that it needs is done. If two units edit the same file, run them one after the other.
4. **Choose a model and an effort for each unit** (see below).
5. **Write a brief for each unit** (see below).
6. **Review each result** before you use it. Read the output, not only the summary. For file edits, read the diff. If a result misses, adjust (see below).

## Choose the model

The model sets capability: knowledge, reasoning, and judgment. A brief can steer a model, but it cannot add to what the model knows. Classes do not specialize by domain. They differ in how hard a problem they can do reliably, and at what price and speed.

| Tier | Use for | Claude example |
|---|---|---|
| frontier | Long, multi-step, or unsolved problems. Use it only when the strong tier at high effort falls short. | Fable |
| strong | Complex coding, analysis, architecture, subtle bugs, unfamiliar domains, ambiguous tasks. The default for the main agent. | Opus |
| mid | Everyday bounded work: code edits that you can describe precisely, documents, data analysis, tool use. The default for workers. | Sonnet |
| small | High-volume work with a clear correct output: search, extraction, classification, summaries. | Haiku |

Map the models that you have to these tiers by capability and price: the cheapest is small, the most expensive is frontier. Use only models that you have access to. Do not change the provider unless the user asks.

To choose, answer two questions about the unit:

1. How long would the unit take a person without AI?
2. How clear is the correct output?

- Short and clear: use the lowest tier that can do it.
- Long, ambiguous, or full of judgment calls: use the strong tier.
- Not sure: use the strong tier. A failure on a small model is hard to separate from a failure in the brief.
- High stakes or output that is hard to check: move one tier up.
- A tight latency need: move one tier down.

Compare the cost per task, not per token. On long or hard work, a stronger model often finishes in fewer turns and costs less in total. On routine work, a lower tier gives the same result for less.

## Choose the effort

Effort sets thoroughness: how much the model thinks, how many files it reads, how many tool calls and tests it runs, and how far it goes before it reports back. At low effort, a model asks for context sooner. At high effort, it reads, runs, and checks more.

- Start at the default effort of the model. If you do not know the default, do not set effort, so that the model uses its default.
- If the model has no effort setting, use its thinking budget. If it has neither, put the effort in the brief, for example "run the tests before you report".
- To save cost, lower effort before you change the model. Lower effort keeps the judgment of the model.

## Write the brief

The subagent knows only the brief. Give it:

- The goal and why it matters.
- The files, paths, and data to use.
- What you already know or ruled out.
- The constraints: what not to touch, what not to do.
- The output: format, maximum length, and what "done" means.

Write a more exact brief for a lower tier, because lower tiers need specific instructions. Stronger tiers handle ambiguity better.

## Combine tiers

- **Orchestrator and workers:** a strong model plans and reviews, and lower-tier workers do the bulk work. This is the default pattern.
- **Executor and advisor:** a lower-tier model does the task and sends hard decisions, plans, or final checks to a stronger model. It gets close to the quality of the stronger model at a fraction of its cost.

## Adjust after a result

1. First make sure that the brief gave the needed context, tools, and scope. If it did not, fix the brief and keep the settings.
2. Change one setting at a time, so that you know what worked. Change effort before the model.
3. Ask: did the subagent not try hard enough, or did it not know enough?
   - **Not hard enough:** it skipped a file, did not run the tests, missed an instruction, or stopped early. Raise effort.
   - **Not enough knowledge:** it had the context, it clearly tried, and it is still wrong or confidently wrong. Use the next tier up at the default effort.
4. If the output is verbose or goes past the scope, lower effort, and state a length or scope in the brief.
5. If quality stays good at a lower effort, try a lower tier. Compare the results before you rely on it.
6. If a stronger model has done only routine work for a while, move the next routine units to a lower tier.

Before you run the same unit many times, run two or three samples on the lower tier and compare them with the higher tier.

## Gotchas

- Effort shapes token use but does not limit it. To limit the output, state a length or a scope in the brief.
- If the subagent writes text for a person, do not ask it to base every claim on numbers. It then cites every number that it measured. Ask for the numbers that support the main claims.
- A subagent result can be wrong in a confident tone. Check its claims before you report them as facts.
