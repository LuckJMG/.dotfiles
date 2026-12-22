---
name: ux-design
description: Design or review how software behaves toward the user's attention, so that it informs without interrupting. Use when you add, change, or review a feature that notifies, alerts, shows status or progress, plays a sound, sends email or push messages, runs in the background, automates a decision, fails or goes offline, or collects user data, in web, mobile, desktop, or CLI software. Also use when the user says "too many notifications", "the app is annoying", "users miss the alert", "how do we tell the user", "make it less intrusive", or asks about error states, defaults, or privacy settings. Covers the choice of channel, frequency, stop controls, failure modes, minimal features, automation, persuasion, and privacy.
metadata:
  sources: |-
    "Calm Technology" by Amber Case (O'Reilly, 2015)
    "Every Frame Perfect" by Niki Tonsky (https://tonsky.me/blog/every-frame-perfect/)
---

# UX design

Attention is the scarcest resource of the user. Each message that software sends takes some of it from the task that the user is doing. The goal is to match the attention that a message demands to the importance of its information.

Calm does not mean quiet. A security breach must interrupt. A finished sync must not. Too few messages is also an error: a user who is never told that a job failed keeps checking, and checking is the most expensive behavior of all.

## 1. List the messages

Before you design or change a feature, list each way that it reaches the user: modal, toast, banner, push notification, email, sound, vibration, badge, status icon, tab title, progress bar, log line, CLI output. For each message, write down:

- The information: what the user learns.
- The importance: what happens if the user misses it for an hour.
- The frequency: how many times per day or week it fires.
- The user's situation: busy in another app, in a meeting, in a public place, on a phone, offline.
- The action: what the user does with it. If the answer is "nothing", the message must be passive or removed.

If the code or the request does not show the importance or the frequency, do not invent it. Treat the message as routine for now, choose its channel by section 2, and tell the user which fact is missing and what it would change. For example: "The data has no severity field, so a security update cannot interrupt."

Then ask whether the message is needed at all. Remove it if the user can learn the same fact from the normal use of the product.

## 2. Choose the calmest channel that works

Use this order, from calm to intrusive. Take the first level that is enough for the importance of the information:

1. Persistent status indicator: an icon, dot, badge, color, or one status line that is always visible and changes with the state. The user checks it only when it changes. Use it for low-importance, ongoing information: sync state, connection, unread count, build health.
2. Ambient change: a gradual change in the periphery, such as a tab title, a favicon, a progress bar, or a soft color shift. Use a fade or pulse, not a sudden jump.
3. Short sound or vibration: a distinct tone or pattern per event type, short, never speech. Always pair it with a visual state, because users miss sounds.
4. Notification: a toast, push, email, or a digest that groups many small messages into one. The user reads it later, and it must be useful without opening the app.
5. Interrupting alert: a modal, a critical push that breaks Do Not Disturb, a page, or an alarm. Use it only if the user must change what they are doing now, for example when data loss or a security risk grows each minute.

Rules for the choice:

- The more often a message fires, the calmer it must be. A message that fires several times a day at level 4 or 5 makes users anxious, and they turn off all messages, including the important ones.
- An important message uses two channels at once, for example a badge plus a push, so that one failed channel does not lose it. Make one of them a status indicator inside the product, because the user cannot mute it and it needs no permission.
- Group frequent, low-importance messages into one digest instead of one message each.
- A positive state is information. Show "saved", "sent", "all systems normal" quietly, so that the user can stop checking.
- All places that show one state must agree at each moment. If a badge says "1 update available", the settings page must not say "Checking for updates…". Read the state from one source, because a contradiction makes the user distrust both messages.
- Describe the state in the fewest bits that work: done or not, or green, yellow, red. Link to the details for the users who want them.
- Prefer a symbol, a color, or a tone over text, and text over speech. Voice and long text take the user's full attention and fail in noise or in another language. Use speech only when the user cannot look, such as turn-by-turn directions.
- Escalate only if the user ignores a message that still matters: tone, then notification, then alert.
- An interrupting alert must say what happened and what to do, in one screen, with the action as the default button.

## 3. Let the user stop each message

These rules apply to levels 3 to 5 of section 2. A passive indicator (levels 1 and 2) needs no stop control, because it does not interrupt. If a background process feeds the indicator, the process still needs its own off or pause control (section 4).

- Give each message an obvious way to stop it: dismiss, snooze, mute this type, or turn off. A button beats a gesture.
- Give each type of message its own setting. A single switch for all messages makes users who are tired of comments also lose the rare alert that matters.
- Put the setting where the message appears, for example "Mute this thread" on the notification itself. Do not hide it in a settings menu.
- An alarm with false positives needs a one-tap silence. Users who cannot silence a false alarm disable the whole feature.
- Let the user choose the time and place of a reminder. A reminder at the wrong moment is noise.
- A countdown or a timer creates anxiety. Make it easy to adjust, snooze, and cancel.

## 4. Design the failure mode

Every feature fails. The edge case is where most harm happens, because its impact is larger than its frequency, and every user is an edge case sometimes: a new user, a slow network, a full disk.

- Define what the feature does when its input never arrives: a webhook that does not fire, a sensor or API that times out, a sync that stalls. Add a second trigger or a timeout for each one.
- Fall back to the plain version of the core function. If smart scheduling fails, the alarm still rings at the set time. If autocomplete fails, the user can still type.
- Before a destructive action, such as a delete or a sync that overwrites data, ask for a specific confirmation: the user types the target name or picks the exact action. Users click a generic "OK" out of habit.
- Tell the user when an action did not happen. Never drop an action silently, and never leave a state that looks like success.
- When the software cannot decide, ask the user. Do not guess, because a wrong silent decision costs more than a question.
- Give each automatic process a visible off or pause control and a manual path for the same job.
- An automatic update must not change the interface without warning or break the core function. Give a way back.

## 5. Use the minimum technology

- Each feature must be built, tested, explained, supported, and secured. Add a feature only if it solves a core problem.
- Do not add a new app, account, device, or interaction mode if an existing one does the job. Use the platform's notification, share, permission, and settings systems, because users already know them.
- Do not make the user maintain the system: no manual updates, pairing steps, or settings that they must check to keep the product working.
- Keep the common action short. If the old way took one step, the new way must not take four.
- Work locally first, and use the network only when the job needs it. The product stays fast and keeps working offline.

## 6. Split the work between machine and person

- Let the software index, sort, compute, and remember. Let the person judge, choose, and handle context.
- Offer ranked options and let the person choose, instead of a silent automatic choice, when the choice depends on context that the software does not have.
- Do not make the person act like a machine: no exact formats, timing, or repeated input that the software can infer or validate.

## 7. Respect social norms and visibility

- Show a clear, persistent indicator whenever the software records audio, video, the screen, or the location. Users and bystanders assume the worst when they cannot tell.
- Release a new capability one part at a time, not all at once. Change one interaction per release, and start with the top support complaints. A full redesign doubles the edge cases.

## 8. Persuade only in the open

If a feature tries to change behavior, such as a habit tracker, a usage limit, or an energy report:

- Make the behavior and its consequence visible, at the moment of the choice.
- Give feedback that is immediate and has one clear action.
- Keep the effort of logging data low.
- Do not shame, punish, or trick the user. A penalty is acceptable only if the user chose it. Dark patterns raise anxiety and lose trust.

## 9. Privacy

If the feature collects new data, or stores, shares, or deletes user data in a new way, read [references/privacy.md](references/privacy.md) before you design it.

## Review a feature

1. List the messages of the feature (section 1), and compare each one with sections 2 to 4.
2. Read the table once to find what step 1 missed, such as a missing message or a user who cannot receive one. Add only new problems to the report. Do not write out the answers.
3. Report each problem with the message, the cause, and the change: the calmer channel, the stop control, or the fallback.
4. If the user asked for a fix, apply the changes of the report. If the user asked only for a review, stop at the report. If only a number is missing, such as a timeout or a retry limit, choose a reasonable value, put it in a named constant, and report it. If a change needs a product decision, a missing fact, or a screen that the code does not have, leave it out and ask.

| | Context | Alert style | Usage | Edge cases |
|---|---|---|---|---|
| User | Who uses it, and with what needs and limits? | How much of the user's focus does it take? | How does the user set it up, and how do they stop each message? | Which users can have trouble: screen reader, no sound, no smartphone, new user? |
| Environment | Where does it run, and what else competes for attention there? | What can block the message: noise, Do Not Disturb, another app? When is it inappropriate? | What can the user not do there: speak, look, type? | What happens offline, with a dead battery, or with a service down? |
| Information | What must the user know to use it? | Does the attention match the importance? Which calmer channel can carry it? | What does the user do with the information? | What happens if the information is wrong or missing? How does the feature ask for help, and what is its plain fallback? |

## Example

A note app shows a modal "Sync complete" after each background sync, and nothing when sync fails.

- Sync complete: low importance, fires many times a day, no action. Replace the modal with a status icon that shows "synced".
- Sync failed: medium importance, rare, the user must act before they lose work. Change the icon to a warning state. If the failure lasts more than a few minutes and the user has unsynced changes, show one notification with "Retry" and "Work offline".
- Fallback: the notes stay editable offline, and the app syncs when the network returns.

## Gotchas

- The team overrates its own message. Every product assumes that its notification is the most important one on the user's device. Judge the importance from the user's day, not from the product's goals.
- A user who is not sure that the software works checks it again and again. A reliable quiet state, such as "all synced", saves more attention than a notification.
- Making an alert easy to silence makes it safer, not less safe, because users stop removing the whole feature.
- Notifications are usually left at the defaults of the framework. Treat each default toast, modal, and email as a design decision.
- A notification that cannot be acted on from where it appears forces the user to open the app, which is the full-attention cost that it was meant to avoid.
