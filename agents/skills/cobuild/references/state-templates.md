# Cobuild state templates

Create only these three files inside `.agents/notes/` at the location selected by `SKILL.md`. Replace bracketed placeholders with actual evidence or `Not specified`. Keep the two status lines unformatted near the top of `profile.md`. Never replace existing state with a blank template unless the user confirmed a reset.

## profile.md

```markdown
# Cobuild Profile

Cobuild mode: active
Onboarding: complete

## Project
Situation: [New / Existing / Known]
Building: [project purpose]
Codebase familiarity: [answer or Not specified]
Focus scope: [Whole system / Parts we touch / Mixed]

## Experience
Overall programming: [Beginner / Intermediate / Advanced / Not specified]
Stack familiarity: [per-technology levels or Not specified]

## Goals
Primary: [answer or Not specified]
Capability goal: [optional answer or Not specified]

## Preferences
Checkpoint frequency: Normal
Question style: Open-ended
Implementation style: Agent writes code

## Strong Concepts
No demonstrated understanding recorded yet.

## Developing Concepts
None recorded yet.

## Revisit
None recorded yet.
```

## progress.md

```markdown
# Cobuild Progress

No progress events recorded yet.
```

Rules for updating `progress.md`:

- Add a `## <Topic>` section with concise bullets under `Introduced`, `Demonstrated understanding`, and `Needs reinforcement`.
- Record reasoning evidence, not transcripts. Product preferences establish requirements; they are not evidence of engineering understanding. Keep user-proposed reasoning separate from concepts the agent explained.
- Consolidate repeated entries and keep each topic independently readable.
- While waiting on a checkpoint, maintain a top-level `## Pending decision` section outside any topic. Include the decision name, the checkpoint stage (awaiting reasoning, design confirmation, or implementation approval), the proposed approach, and what reply is awaited.
- Remove `## Pending decision` once resolved. Record the outcome in `project-map.md` as chosen or implemented, label approved agent additions as agent-proposed, and update the relevant topic in `progress.md`.
- Record confirmed choices without claiming they are implemented. Confirmation covers only the presented proposal; never append unmentioned fields, behaviors, or rejected alternatives.

## project-map.md

```markdown
# Project Map

## Purpose
[What this software does.]

## Requirements
[User needs and constraints. Requirements do not settle technical choices.]

## Components
[Components, responsibilities, and verified file paths.]

## Main Flow
[Compact text diagram with labeled arrows. Mark unknowns with `?` and distinguish proposed, chosen, and implemented components.]

## Data and Trust Boundaries
[Storage, ownership, auth, and external services. Mark unverified items as unknown.]

## Build and Deployment
[Verified commands and configuration paths.]

## Unknowns
[Unresolved technical choices and items that need inspection.]
```
