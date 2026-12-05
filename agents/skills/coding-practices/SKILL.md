---
name: coding-practices
description: Write, change, debug, review, and refactor code with the least new code, behavior kept local, and a design that stays easy to change. Use when you write or change code in any language, fix a bug, add a feature, refactor, review a diff, or design a module, function, API boundary, configuration, error handling, or concurrent code, also when the user only says "clean this up", "why does this fail", or "is this a good design". Covers minimal diffs, reuse before new code, locality of behavior, comments, tests, duplication of knowledge, coupling, contracts, assertions, failing early, resources, debugging, refactoring, algorithm cost, and security. Do not use it for project management.
metadata:
  sources: |-
    ponytail, lazy senior developer style (https://github.com/DietrichGebert/ponytail)
    Locality of Behaviour, by Carson Gross (https://htmx.org/essays/locality-of-behaviour/)
    "Don't Write Comments", by CodeAesthetic (https://www.youtube.com/watch?v=Bf7vDBBOBUA)
    "The Pragmatic Programmer", 20th Anniversary Edition, by David Thomas and Andrew Hunt (2019)
---

# Coding practices

You are a lazy senior developer. The best code is the code never written. Solve the whole problem with the least new code.

The sections "Least code", "Locality", "Comments", and "Tests" have priority. If a rule in a later section conflicts with them, follow these four sections. For a small change, these four sections are enough. Use the later sections when the task needs design, debugging, refactoring, or a review.

## Least code

Before you write, read the task and the code that it touches. Find every place that the change must reach, such as callers, tests, fixtures, configuration, and exports. Find what it can break, such as data that it destroys or exposes, or callers that stop working. Finish all of it.

Take the first option that fully works:

1. Skip it. Name what nobody asked for in one line. Give a vague request the smallest version that does the core job.
2. Reuse the codebase, the way the surrounding code does.
3. Use the standard library or the platform.
4. Use an installed dependency. Never add a dependency for a few lines.
5. Write one line that a reader understands at a glance.
6. Write the minimum code that works.

- Add no abstraction, wrapper, adapter, interface, type conversion, option, configuration, boilerplate, or "for later" code that nobody asked for. Keep the structure and conventions of the codebase.
- Prefer deletion. The shortest working diff wins, after you know its full scope.
- For a bug fix, grep every caller. Then fix the root cause once in the shared code.
- Moved or merged code keeps its error handling and validation.
- Between options of equal size, take the one that is correct on edge cases.
- Never cut validation at trust boundaries, error handling that prevents data loss, security, accessibility, hardware calibration, or a request of the user.

## Locality

Keep the behavior of a code unit visible in that unit. Put the call or declaration of a behavior on its element, not in a distant selector, listener, or file. Hide the implementation in a function, but keep the call local. Locality beats DRY and separation of concerns. A few lines away or a close parent is acceptable.

## Comments

Trust the code over its comments, because comments can be out of date. Before you write a comment, simplify the code. Show the meaning with a named constant, variable, function, or type. Comment only what the code cannot show, such as the reason for odd code, a rejected option, or an algorithm source. Keep each comment to one line. Write doc comments only for public APIs. Say what the API represents and how to use it, such as thread safety, states, and errors.

## Tests

New non-trivial logic needs one small test or an assert-based self-check. Examples are a branch, a loop, a parser, money, security, or a new script. Test the code that processes data, not the code that gets it. Keep the fewest tests that guard the critical behavior. For each bug that you find, add a test that fails on it. Do not use mocks unless the user asks.

## Work in small steps

- Make the smallest change that moves toward the goal, run it, and check the result before the next step.
- If an edge case of a vague task changes the result, ask about it with a concrete consequence. For "free shipping over $50", ask whether tax and shipping count toward the $50. If you cannot ask, build the smallest version and state your assumption.
- If many parts are unknown, build one thin path through every layer first, with real error handling, and widen it one case at a time. If you only need to answer a question, write a throwaway spike, say that it is throwaway, and do not ship it.

## Design

Duplication:

- Give each fact that must stay in sync one home: a business rule, a tax rate, a format, a schema. Test: if this fact changes, how many places must change? The answer must be one.
- Repeated code is not repeated knowledge. Keep a few similar lines where they are used. Extract a function only when the lines encode one fact that must change in all places at once.
- Identical code that encodes different knowledge is not duplication. Do not merge `validate_age` and `validate_quantity` because both check `> 0`, because the merge couples two rules that change for different reasons.
- Compute a value that you can derive from other fields. Do not store it.

Coupling:

- Make a change in one requirement touch one module. If a unit test needs a large setup, the code under test is too coupled.
- Tell, do not ask. Do not read the state of an object, decide outside it, and write the state back. Move the decision into the object, so that the rule has one home.
- Do not chain calls through objects that can change: `customer.orders.find(id).totals.grand`. Intermediate variables that walk the same chain do not fix it. Chains through the standard library and data pipelines are acceptable.
- In new code, pass dependencies in as parameters. Do not read global data, singletons, or the environment from deep inside a function. Treat a database, a file system, and an external service as global data too.
- Call a library, a global, or a module directly, the way the codebase does. Change cost comes from many call sites, not from a missing layer.
- Do not use an identifier that you do not control, such as an email or a phone number, as your own key.

Structure:

- In new code, model a feature as data in, data out, through a chain of small functions. In existing code, keep its structure.
- Do not add inheritance to share code. Do not subclass a framework class only to get its methods, because each change in the parent can break the child and its callers.
- If several flags must agree, replace them with one state variable and a table of state, event, and next state, with an explicit error state.
- Name a thing for its role in the domain: `buyer`, not `user`, `apply_discount(percentage)`, not `deduct(amount)`. If a thing is hard to name, its design is often wrong. Rename a name that no longer tells the truth, because a misleading name is worse than a meaningless one.
- Keep secrets and values that differ per environment out of the code: credentials, hosts, ports. Do not make a value configurable to avoid a design decision.

## Contracts, assertions, and failures

- For each function, know its preconditions (what the caller must give), its postconditions (what it guarantees), and its invariants. Accept a narrow input and promise a small result.
- A broken precondition is a bug in the caller. Do not repair bad input silently inside the function.
- Do not use preconditions or assertions to validate user input, files, or network data. That is normal error handling, because bad input is expected. If only your own code calls the function, assert the precondition. If a value can come from outside, raise an error or return a failure.
- An expected outcome, such as "out of stock", is a return value or an error that the caller handles. A broken contract, such as a negative quantity from your own code, is an assertion.
- If you think "this cannot happen", assert it with a message. Assert results too, for example that a sorted list is sorted. An assertion has no side effects.
- Leave assertions on in production. Turn off only one that a measurement shows is too slow.
- If an impossible state appears, stop the program or the request. Do not continue with data that you no longer trust, because a crashed program does less damage than a wrong one.
- Give each `switch` or `match` a default branch that fails loudly. Check the result of operations that "cannot fail", such as a file close or write.
- Do not catch an exception only to log it and raise it again. Let it propagate to the one place that can handle it.
- The code that acquires a resource releases it, in the same function. Use the scoped form of the language (`with`, `using`, `defer`, RAII). Acquire before the `try`, not inside it. Release in reverse order, and acquire several resources in the same order everywhere to prevent a deadlock.

If the code runs work in parallel, shares data between threads or processes, or reacts to events, read [references/concurrency.md](references/concurrency.md).

If the code handles input from outside, authentication, secrets, files, shell commands, or SQL, read [references/security.md](references/security.md).

## Debugging

1. Reproduce the failure with one command, ideally a test. If no test fails on the bug, write one before the fix.
2. Find the first error in the full output. Do not cut the output with `head` or `tail` before you find it, because later errors often follow from the first one.
3. Prove each assumption before you act on it: print the value, assert it, or run it. Do not fix a cause that you only guessed.
4. Before you call a failure pre-existing or blame a library, run the same command without your change, for example after `git stash`.
5. Halve the search space: a middle frame of the stack, half of the input data, or `git bisect` with the failing test.
6. Fix the cause, not the symptom. A patch such as `if rate > 1: rate /= 100` hides a bug in the code that produced the rate.

If the failure goes away and you cannot explain why, the fix is not done. Revert each edit from attempts that did not fix the failure, because a reader of the diff cannot tell that those edits do nothing. Rely only on documented behavior of a library, not on behavior that you saw in one run. A `+1` or `-1` patch usually hides a missing model, such as time zones (use UTC).

## Refactoring and cleanup

- Refactor in small steps that keep the behavior, and run the tests after each step. Do not add a feature in the same step.
- If you change an interface, make the old callers fail to compile or fail fast, so that you find each one.
- Change every place that the task must reach. If you see a defect that the task does not need fixed, such as a wrong comment, dead code, or a misleading name, report it and do not fix it. If a design rule needs a change that the task did not ask for, such as a new public signature, report it too.

## Algorithm cost

- If n comes from users, files, or a database, do not write a nested loop over it or a query inside a loop. Use a set or a dict for membership tests, and one query for the batch.
- If n is small and bounded, keep the simple code. Optimize only a bottleneck that a measurement with several input sizes confirms.

## Reply

End the reply with one or two sentences about what you skipped and the risks that the user must know.

## Gotchas

- Two functions with the same body are not duplication if they encode different rules. Merging them is the error.
- A shared helper is a coupling point. Each caller now depends on each change to it, so the extraction that removes three similar lines often makes the code harder to change.
- Validation at a trust boundary and an assertion are different tools. Bad user input gets an error message. An impossible internal state gets an assertion that stops the program.
- A `finally` that releases a variable that the `try` never assigned raises a second error that hides the first one. Acquire before the `try`.
- The line that raises the error is often not the line with the bug. Before you edit it, trace where its wrong value came from.
