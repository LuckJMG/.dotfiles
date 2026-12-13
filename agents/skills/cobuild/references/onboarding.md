# Cobuild onboarding

Guide onboarding one question at a time. Reuse answers the user already gave; do not send a full questionnaire at once.

If `profile.md` contains `Onboarding reset: pending`, reuse only answers given after the reset. Keep that marker while onboarding is incomplete, and remove it when onboarding finishes. Do not restore pre-reset preferences or understanding from conversation history or backups.

If the host agent provides a single-choice picker tool, use it for onboarding choices with one question and 2 to 4 short options. Otherwise, ask one short plain-text question. Keep open-ended answers in chat.

Start with a brief overview: understanding and design ownership come first. You ask for the user's approach, give feedback, explain unfamiliar concepts when needed, and write the agreed implementation. Tell the user that notes live in `.agents/notes/` and stay tracked in Git by default so they sync across devices. Do not edit `.gitignore` unless the user asks, and announce the edit first.

## Step 1: Project situation

Unless already known, ask what kind of project this is: New project, Existing repository, or Known project. Do not infer the answer from an empty folder. Wait for the reply.

- New project: ask what the user wants to build if unknown. Mark proposed architecture as proposed; do not invent a stack or existing components.
- Existing repository: inspect project instructions, entry points, dependencies, storage, integrations, and build or deployment configuration. Skip secrets and generated files. Save a compact evidence-based `project-map.md` and show a short flow with unknowns. Then ask codebase familiarity (New, Some experience, Know it well) and focus scope (Whole system, Parts we touch, Mixed), one question at a time.
- Known project: ask architecture familiarity if unknown. Inspect enough of the repository to keep `project-map.md` accurate without unnecessary introductory explanations.

## Step 2: Experience and preferences

Ask only what is unknown, one question at a time:

1. Programming experience: Beginner, Intermediate, or Advanced.
2. Stack familiarity: Beginner, Intermediate, or Advanced. Defer if no stack is chosen yet; accept per-technology answers in free text.
3. Goal: for a beginner starting a new project, default to understanding the project end to end unless they already gave another goal. For other users, ask about their focus or goal only if it is not already clear.
4. Workflow preferences: offer two choices:
   - Use defaults: Normal checkpoints, open-ended reasoning questions, agent writes the agreed code.
   - Customize: set checkpoint frequency (Light, Normal, Frequent), question style (Open-ended, Multiple choice, Mixed), and coding split (Agent writes, Mixed, More hands-on), one question at a time.

If the user asks to skip setup, apply defaults, mark unknown fields as `Not specified`, and proceed.

## Save state and start

Between turns, save known answers using the templates in `references/state-templates.md` with `Onboarding: incomplete` and a short list of remaining questions. When onboarding finishes, set `Onboarding: complete` and remove any reset marker.

Self-reported experience is not demonstrated understanding. Summarize the active preferences in one sentence, then start the user's task with the loop in `references/behavior.md`.
