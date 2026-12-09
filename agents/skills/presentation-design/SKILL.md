---
name: presentation-design
description: Plan, structure, write, and review a slide deck or a talk so that the audience gets one message and acts on it. Use when the user asks for slides, a deck, a presentation, a pitch, a briefing, a talk, or a storyboard, or asks to "turn this analysis into a presentation", "make the deck tell a story", "prepare my talk", or "this deck is too dense", also for a deck that people read without a speaker. Covers context, the Big Idea, storyboard, story structure, narrative order, action titles, horizontal and vertical logic, slide layout, build-up sequences for a live talk, the version to send after the talk, speaker notes, and review. Do not use it for the design of one chart or table.
metadata:
  sources: |-
    "Storytelling with Data" by Cole Nussbaumer Knaflic
---

# Presentation design

A deck is a story with a beginning, a middle, and an end. The audience must remember the message and act on it. Slides support the story. They do not replace it.

Do the steps in order. Do not open the slide tool before step 3 is done, because work in the tool makes it hard to cut slides that do not serve the message.

## Step 1: Understand the context

Answer these questions. If the user did not give the answer and you cannot find it, ask the user. If you cannot ask, state your assumption in the reply and continue.

1. Who is the audience? Name one specific audience, for example the decision maker. If two audiences have different needs, make two decks.
2. What is your relation to the audience? If they do not know you, you must build credibility. If they trust you, you can lead with the answer.
3. What must the audience know or do? Write the action with a verb: approve, fund, change, stop, choose. If no action fits, recommend next steps, because a concrete proposal starts a discussion and "that is interesting" ends one.
4. How will the audience get the deck?
   - Live talk: the speaker controls the order and answers questions. Slides are sparse.
   - Sent and read alone: the reader controls the order. Each slide must explain itself.
   - Both: see step 6.
5. Tone: a success, a warning, or a neutral status.
6. Time: how many minutes the talk has.

If someone else asked for the deck, also ask: What does a successful outcome look like? What biases does the audience have? Which facts weaken the case? Include data that goes against the point, because an audience that finds a hidden weakness stops trusting the whole deck.

Compute every number that the story uses from the data, in code. If a number of the user differs from the computed number, use the computed number and tell the user. If a fact that the audience needs is missing, such as a cost, write a visible placeholder such as `[cost]` and list it in the reply. Do not invent it.

Then write two items and show them to the user:

- Big Idea: one complete sentence that gives your point of view and what is at stake. Example: "The pilot summer program improved student perceptions of science, so approve the budget to continue it."
- 3-minute story: one paragraph that tells the full message without slides. If the time slot gets shorter, this paragraph is the talk.

If you cannot write the Big Idea, you do not know the message yet. Do not make slides.

## Step 2: Build the story

Use the three-act structure.

Beginning (the plot). Answer these questions in terms of the audience. The audience is the main character, not you or your team.

- Setting: when and where does the story take place?
- Main character: who drives the action?
- Imbalance: what changed, or what is the problem?
- Balance: what does the audience want to happen?
- Solution: how will the change happen?

Tension between "what is" and "what could be" makes the audience care. If you think that there is no problem, frame the story as a risk, a missed opportunity, or a cost of no action. A story where everything is fine does not lead to action.

Middle. Convince the audience to accept the solution. Choose from these items:

- Background that develops the problem.
- External context or comparison points.
- Examples that show the problem.
- Data that shows the problem.
- What happens if nobody acts.
- The options, and the benefits of the recommended option.
- Why this audience is the one that can decide.

Frame each item in terms of what motivates the audience: money, competition, market share, saved resources, or a new skill.

End. Give a clear call to action. Tie it back to the problem from the beginning, and repeat any urgency.

Before you continue, read the story again. Is it honest? Does it neither exaggerate nor soften the problem? If not, fix the story.

## Step 3: Write the storyboard

Write the storyboard as plain text, one line per slide, in order. Each line is the headline of the slide: a complete sentence with the point of the slide. These headlines become the slide titles.

Choose the order:

- Lead with the ending: start with the call to action, then give the support. Use it when the audience trusts you, is busy, or wants the answer and not the process. It also tells the audience at once what role it plays.
- Chronological: problem, data, analysis, finding, recommendation. Use it when you must build credibility or the audience cares about the process.

Use repetition, because an audience remembers what it hears three times:

1. Executive summary slide: tell the audience what you will tell them. Each bullet matches the title of one later slide, in the same order.
2. The body slides: tell them.
3. Recap slide: tell them what you told them, with the actions or decisions that you need.

For a long deck, treat each chart sequence as a subplot inside the main story.

Example storyboard for a five-minute pricing talk, ordered chronologically:

```text
1. Launch our product within the 2014 market range of $180-$260 (summary)
2. Five products compete in our market
3. Products A and B launched at high prices
4. Products C, D, and E launched below the existing prices
5. After each launch, the price rose at first and then fell
6. In 2014, prices converged to an average of $223
7. Approve a launch price within $180-$260 (call to action)
```

Show the storyboard to the user and agree on it before you make slides. A change here costs one line. A change after the slides exist costs much more. If you cannot ask, continue and put the storyboard at the top of the reply.

## Step 4: Design each slide

One slide makes one point.

- Use an action title: the point of the slide as a sentence, for example "Estimated 2015 spending is above budget", not "2015 Budget". The title is the first thing that the audience reads.
- Vertical logic: the title, the text, and the visual on a slide support one another. Remove all content that does not support the title.
- Start from a blank layout. Do not use the built-in bullet placeholders, because bullets turn the slide into a script that the speaker reads aloud.
- Do not put text on a live slide that the speaker will say. If the audience reads a dense slide, it does not listen. The executive summary and recap slides are the exception: one short line per point.
- Move detail that the audience can need, but that does not support the point, to an appendix.
- Do not put a full table on a live slide. Show the point of the table as a chart or as a large number, and put the table in the appendix.
- If one thing is very important, make it the only thing on the slide. One or two numbers are a slide of large text, not a chart.
- Readers scan from the top left in a "z" pattern. Put the takeaway at the top left.
- Left-align text. Align all elements on clean vertical and horizontal lines. Keep the margins empty and keep white space.
- Use one font for the whole deck. Make the title larger than the body and the footnote smaller.

Color across the deck:

- Use a white background. Dark backgrounds pull the eye from the data and light text on dark is harder to read. If the brand template forces a dark background, reverse the logic: black is the base, grey recedes, white stands out, and a bright color such as yellow works for emphasis.
- Make everything grey and give only the point of the slide a strong color. Keep one emphasis color for the whole deck, so that the audience learns where to look first.
- If a category has a color on one slide, keep that color on all slides. Do not use that color for something else.
- Change the color scheme only to signal a change of topic or tone, never for variety.
- Show data of the same kind with the same chart type and layout on every slide, so that the audience learns to read it once.

## Step 5: Build a chart up in a live talk

If a chart shows more than the one point that you discuss, the audience looks at the other parts and stops listening. Show one part at a time:

1. Show the empty chart with only the title and axes. Say what the axes measure and how to read the chart.
2. Add or highlight one part of the data per slide, with the words that explain it. Put the rest in grey or leave it out.
3. Keep the base visual, the scales, and the category order the same on every slide. Move only the emphasis. A new order forces the audience to learn the chart again.
4. End with the full chart and the conclusion.

Make each step a separate slide, or use animation. Use only the appear and disappear effects. Do not use fly-in, fade, or other motion effects, because they distract like a 3D chart.

## Step 6: Make the live version and the sent version

A deck for both the live talk and later reading serves neither: it is too dense for the screen and too thin to read alone. Make two versions:

- Live: the sparse slides and build-up sequences of steps 4 and 5. The speaker gives the "so what" aloud.
- Sent (pre-read, handout, or for people who were absent): the same storyboard, with one fully annotated visual per sequence and the "so what" of each slide written on it. A dense combined chart is good here and bad in a live talk.

If you use animation on one slide, put the final annotated version on top, so that the printed or sent slide shows it. If you use one slide per step, send only the final annotated slide of each sequence.

## Step 7: Write the speaker notes

For a live talk, write notes for every slide:

- The point of the slide, as the speaker will say it.
- The facts and numbers that are not on the slide.
- The transition to the next slide. Transitions are where speakers lose the thread.

At the start of the talk, the speaker states the structure and the role of the audience. Examples:

- Lead with the ending: "Today I will start with what we ask of you. Then I will show the analysis behind it."
- Audience that will interrupt: "Write down your questions. I will leave time at the end for each question that the talk does not answer."

Tell the user to rehearse aloud at least once, because rehearsal exposes weak transitions.

## Step 8: Review

Before you deliver, make sure that each item is true:

- [ ] Horizontal logic: the slide titles alone, read in order, tell the full story.
- [ ] Reverse storyboard: write down the main point of each slide. The list matches the storyboard. If not, add, remove, or move slides.
- [ ] Vertical logic: on each slide, the title, the text, and the visual support one point.
- [ ] The first slide states what the talk covers, and the last slide states the call to action and ties it to the problem from the start.
- [ ] The executive summary bullets match the slide titles in order.
- [ ] Live slides are sparse. No slide is a script, and no full table is on a live slide.
- [ ] Colors and chart types are consistent across slides, and one emphasis color shows where to look.
- [ ] The sent version explains itself without a speaker.
- [ ] Every number in a title or a note is correct and compares like with like.

Then get a fresh read. Give the deck, without your notes and context, to someone who does not know the topic, or to a new agent context. Ask what they look at first, what they think the point is, and what questions they have. If their answer differs from the Big Idea, fix the slides where they went wrong. If no fresh reader is available, tell the user that this check is not done.

## Gotchas

- An agent that gets a finished analysis tends to show all of it, as proof of the work. The audience needs the two or three findings that support the action. Put the rest in the appendix or leave it out.
- Descriptive titles ("Q3 results", "Survey data") feel safe but fail the horizontal logic check. Rewrite each one as the conclusion of its slide.
- A storyboard made inside the slide tool leads to a deck that says nothing clearly. Write the storyboard as plain text first, even if the user only asks for "the slides".
- Numbers in titles and notes are easy to get wrong. Compute each one in code from the data, and do not do the arithmetic in your head.
- If you render the slides, look at every rendered image for text that is cut off, overflows its box, or overlaps a chart. Text that fits in the code often does not fit in the render.
