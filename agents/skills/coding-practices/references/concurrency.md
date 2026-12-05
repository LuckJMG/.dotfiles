# Concurrency and events

## Find the work that can overlap

- Do not impose an order that the problem does not need. If "A must run before B" is not a real dependency, it is temporal coupling.
- List the steps of the workflow and mark which ones depend on each other. Run the independent ones at the same time.
- Overlap work that waits outside the code: database queries, network calls, file I/O. Split CPU-heavy work into independent chunks, run them in parallel, and combine the results.
- Add concurrency only if the task needs the speed, because each parallel path is a new chance of a shared-state bug.

Example: three independent fetches in sequence take the sum of their times. Start all three, then wait for all of them.

## Shared state

- Shared state is any mutable data that two pieces of code can reach at the same time. It includes files, databases, external services, the current directory, and environment variables, not only memory.
- A check-then-act sequence is not atomic. Between `if stock > 0` and `stock -= 1`, another caller can take the last item.
- Make the resource do the check and the change in one operation, such as `take_if_available()`. Do not trust each caller to follow a locking convention.
- Release a lock on every path, with the scoped form of the language.
- If a task needs two resources, make the pair one resource with one operation, instead of nested calls that must give back the first resource when the second fails.
- Prefer no shared mutable state: immutable data, single ownership, or actors.
- If a failure is random and hard to reproduce, suspect a concurrency bug first.

## Actors

- An actor has private state and a mailbox, handles one message at a time, and shares nothing. It needs no locks.
- Messages are one-way. A reply is another message to an address that the sender gives.
- Use an existing actor runtime or library, such as Erlang or Elixir processes. Do not build your own from threads and locks.

## Events

Choose one structure for code that reacts to events:

- State machine: a table of state, event, and next state, with an explicit error state, when the reaction depends on the current state.
- Observer: a list of callbacks. It needs no library, but it couples the observers to the source and runs synchronously.
- Publish and subscribe: named channels that decouple senders from receivers. Use a library or a service. A publisher cannot see who listens, so log a trace ID with each message.
- Streams: treat events as a collection that you can filter, map, and combine over time.
