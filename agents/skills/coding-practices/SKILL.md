---
name: coding-practices
description: Design, write, debug, test, and refactor code so that it stays easy to change, by the practices of "The Pragmatic Programmer". Use when you write or change code in any language, fix a bug, write tests, refactor, review a diff, or design a module, class, function, API boundary, configuration, error handling, or concurrent code, also when the user only says "clean this up", "why does this fail", "make this testable", or "is this a good design". Covers easy-to-change design, duplication of knowledge, coupling, contracts, assertions, failing early, resources, data pipelines, inheritance, configuration, debugging, testing, refactoring, naming, algorithm cost, and security. Do not use it for the visual design of an interface or for project management.
metadata:
  sources: '"The Pragmatic Programmer", 20th Anniversary Edition, by David Thomas and Andrew Hunt (2019)'
---

# Coding practices

Judge each change by one question: does it make the code easier or harder to change later? The other rules here are special cases of that question. If you cannot predict what will change, make the code small and replaceable. Do not add layers for a future that you cannot see.

## Work in small steps

- Make the smallest change that moves toward the goal, run it, and check the result before the next step. The speed of feedback limits the safe size of a step.
- A step is too big if it needs a guess about the future: a hook "for later", a parameter that nobody uses, an extension point with one implementation.
- Before you build from a vague task, ask about the edge cases and show a concrete consequence. For "free shipping over $50", ask whether tax and shipping count toward the $50. If you cannot ask, state your assumption.
- Implement a rule that names people or values ("only supervisors") as a general mechanism plus data ("authorized roles"), because the rule changes more often than the mechanism.
- If many parts are unknown, build one thin path through every layer first, with real error handling, and widen it one case at a time. If you only need to answer a question, write a throwaway spike, say that it is throwaway, and do not ship it.

## Design

Duplication:

- Give each piece of knowledge one home: a business rule, a constant, a format, a schema. Test: if this fact changes, how many places must change? The answer must be one.
- Identical code that encodes different knowledge is not duplication. Do not merge `validate_age` and `validate_quantity` because both check `> 0`, because the merge couples two rules that change for different reasons.
- Compute a value that you can derive from other fields. Do not store it.
- Delete a comment that repeats the code. Improve the name instead.
- Before you write a helper, search the codebase for an existing one.

Coupling:

- Make a change in one requirement touch one module. If a unit test needs a large setup, the code under test is too coupled.
- Tell, do not ask. Do not read the state of an object, decide outside it, and write the state back. Move the decision into the object, so that the rule has one home.
- Do not chain calls through objects that can change: `customer.orders.find(id).totals.grand`. Intermediate variables that walk the same chain do not fix it. Chains through the standard library and data pipelines are acceptable.
- Pass dependencies in as parameters. Do not read global data, singletons, or the environment from deep inside a function. Treat a database, a file system, and an external service as global data too.
- If something must be global, put it behind a small API that you control.
- Wrap a third-party API in your own function when several places call it or when it is likely to change, so that one adapter holds the vendor calls. Do not wrap a library that one place uses.
- Do not use an identifier that you do not control, such as an email or a phone number, as your own key.

Structure:

- Model a feature as data in, data out, through a chain of small functions. Pass data from one function to the next instead of keeping it in object state.
- If a step can fail, return a result-or-error value and let the chain stop at the first error, instead of a check after every call.
- Prefer interfaces for polymorphism, delegation ("has a") to reuse a service, and mixins or traits to share functions. Do not subclass a framework class only to get its methods, because each change in the parent can break the child and its callers.
- Write code that depends on the current state as a state machine: a table of state, event, and next state, with an explicit error state. It replaces several flags that must agree.
- Name a thing for its role in the domain: `buyer`, not `user`, `apply_discount(percentage)`, not `deduct(amount)`. If a thing is hard to name, its design is often wrong. Rename a name that no longer tells the truth, because a misleading name is worse than a meaningless one.
- Put values that change per environment, customer, or release outside the code: hosts, ports, credentials, rates, log levels. Read them once at startup behind a small API. Do not make a value configurable to avoid a design decision.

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

1. Read the whole error message first.
2. Reproduce the failure with one command, ideally a test that fails. Write the test before the fix.
3. Make sure that you see the wrong value before you chase it. Prove each assumption: print it, assert it, or test it.
4. Suspect your own code and the last change before the library, the compiler, or the OS.
5. Halve the search space: a middle frame of the stack, half of the input data, or `git bisect` with the failing test.
6. Fix the cause, not the symptom. A patch such as `if rate > 1: rate /= 100` hides a bug in the code that produced the rate.
7. After the fix, search for the same mistake in other places, and keep the test.

Do not program by coincidence. If you cannot explain why the code works, it works by luck. Rely only on documented behavior. Remove calls that you added by trial and error and that do nothing. A `+1` or `-1` patch usually hides a missing model, such as time zones (use UTC).

## Testing

- Write the test before or with the code. A test is the first caller of the code, and code that is hard to test is too coupled.
- Test against the contract: rejected bad input, boundary values, and the guarantees over a range of input.
- For a parser, a serializer, a sort, a merge, or money arithmetic, write property tests: length is kept, a round trip returns the input, the sum before equals the sum after. Copy each failing case from a property test into a normal unit test.
- Turn each manual check (a REPL session, a debug print) into a kept test.
- Cover states, not lines. `a / (a + b)` runs on every line in a test and still fails when `a + b` is 0.
- To check that a test works, break the code on purpose and make sure that the test fails.
- Keep all tests green. Do not depend on exact timestamps, pixel positions, or error wording.
- Do not chase 100% coverage or write tests that only restate the code.

## Refactoring and cleanup

- Refactor in small steps that keep the behavior, and run the tests after each step. Do not add a feature in the same step.
- Refactor when you see duplicated knowledge, a change that touches many modules, a name that lies, or right after a test passes.
- If you change an interface, make the old callers fail to compile or fail fast, so that you find each one.
- Fix a small defect that you meet in the code that you touch: a wrong comment, dead code, a misleading name. If you cannot fix it now, leave a clear marker, such as a `TODO` with the reason or a "not implemented" error. Do not start a large cleanup outside the task. If a design rule needs a change to a public signature that the task did not ask for, such as removing a global from every function, report it and do not make it.
- Comment why, not how: the reason, the rejected option, the trade-off. Document the public API next to the code.

## Algorithm cost

- For each loop over data, estimate how the cost grows: one loop is O(n), a nested loop is O(n·m), a halving search is O(log n).
- Ask how large n can get. If n is small and bounded, keep the simple code. If n comes from users, files, or a database, avoid a nested loop or a query inside a loop. For example, use a set instead of a list for membership tests.
- Measure with several input sizes before you optimize. Optimize only a confirmed bottleneck.
- Use the library sort and search.

## Gotchas

- Two functions with the same body are not duplication if they encode different rules. Merging them is the error.
- A shared helper is a coupling point. Each caller now depends on each change to it.
- Validation at a trust boundary and an assertion are different tools. Bad user input gets an error message. An impossible internal state gets an assertion that stops the program.
- A `finally` that releases a variable that the `try` never assigned raises a second error that hides the first one. Acquire before the `try`.
- Too much configuration is as bad as none. A system with thousands of options needs weeks for each change.
- An O(n²) algorithm can beat an O(n log n) one for small n. Measure before you replace it.
- A fix that touches only the failing line is suspect. Find where the wrong value came from.
