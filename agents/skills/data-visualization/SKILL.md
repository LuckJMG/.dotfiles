---
name: data-visualization
description: Make or review charts, graphs, tables, slides, decks, dashboards, and reports that show data to an audience, so that the audience gets one clear message. Use when you write plotting code in any tool (matplotlib, seaborn, plotly, ggplot, Excel, D3, Vega), build a slide or report with numbers, or fix a chart or a table, also when the user only says "make this chart better", "visualize this data", "present these results", or "this graph is confusing". Covers context, choice of visual, clutter, focus of attention, design, and story structure. Do not use it for exploratory plots that only you read to find patterns.
metadata:
  sources: |-
    "Storytelling with Data" by Cole Nussbaumer Knaflic
    "Manual of Tabular Presentation" by Bruce L. Jenkinson (US Census Bureau, 1949)
    "The Design Philosophy of Great Tables" by Rich Iannone and Michael Chow (Posit, 2024)
---

# Data visualization

These rules apply to explanatory visuals: a visual that tells an audience one specific thing. They do not apply to exploratory analysis, where you plot data to find what is interesting.

Do the six steps in order. Do not start with the tool or the chart type. Tool defaults do not know the message, so change each default that does not serve it.

## Step 1: Understand the context

Before you make a visual, answer these questions. If the user did not give the answer and you cannot find it, ask the user. If you cannot ask, state your assumption in the reply.

1. **Who** is the audience? Name one specific audience, for example the decision maker. Do not write for "all stakeholders". If there are two audiences with different needs, make two versions.
2. **What** must the audience know or do? Write the action with a verb (approve, change, invest, stop). If no action fits, recommend next steps.
3. **How** will the audience get the content?
   - Live presentation: the speaker controls the order. Keep slides sparse and put on them only what supports the spoken words.
   - Written report or email: the reader controls the order. Put more detail and explicit text on the page, because nobody is there to answer questions.
4. **Tone**: Is it a success, a warning, or a neutral status? The tone sets color and words.
5. **Data**: Choose the data after you know the audience and the action. Include data that goes against the point. A one-sided story is misleading and loses credibility.

Then write two items:

- **Big Idea**: one complete sentence. It gives your point of view and what is at stake. Example: "The pilot program improved student perceptions of science, so approve the budget to continue it."
- **3-minute story**: one paragraph that tells the full message without visuals.

If you cannot write the Big Idea, you do not know the message yet. Do not make the visual.

For a deck or report, write a storyboard first: one headline per slide or section, as plain text, in order. These headlines become the slide titles. Agree on the storyboard with the user before you make the content.

## Step 2: Choose the visual

Use the visual that is easiest for the audience to read. Prefer a familiar type, so that the audience spends effort on the message and not on how to read the chart.

| Data and goal | Use |
|---|---|
| One or two numbers | Simple text: the number, large, with a short sentence. No chart. |
| Many values, mixed audience, each reader looks up a different row, or mixed units | Table with light grey borders or none |
| Table where the reader must find high and low values | Heatmap: one color, saturation shows magnitude, always with a legend |
| Relation between two variables | Scatterplot |
| Trend over continuous time | Line graph |
| Change between two points in time across categories | Slopegraph |
| Comparison across categories | Bar chart. Horizontal bars are the default, mainly for long labels. |
| Totals and their parts | Stacked bar. Only the bottom series and the total share a baseline. |
| Parts of a whole on a negative-to-positive scale (Likert data) | 100% stacked horizontal bar. Show the absolute totals too if they matter. |
| Start value, additions, subtractions, end value | Waterfall chart. Without built-in support, use a stacked bar with an invisible first series. |
| Values of very different magnitudes | Square area chart (the only area chart to use) |

If you choose a table, read `references/tables.md` before you build it.

Rules for the chart types:

- **Bar charts**: always start the axis at zero, or the comparison is false. Make bars wider than the gaps between them.
- **Line graphs**: use lines only for continuous data. A line between categories implies a connection that does not exist. A nonzero baseline is permitted. Say so, and do not zoom so far that small changes look large. Draw a period with no record as a break in the line, not as zero, because zero claims a value that the data does not give. Draw zero only for a real zero in the data. State the breaks in the footnote: "Breaks are months with no record."
- **Time axis**: use equal intervals. Do not mix decades and years on one axis. If the trend matters more than each date, label only every Nth tick.
- **Forecast**: show actual data as a solid line and the forecast as a thinner dashed line. Label the two parts, and shade the forecast region lightly.
- **Range**: to show an average with a range, show the range as a light band around the line.
- **Slopegraph**: if many lines overlap, or if you must control the category order, use a bar chart or a 100% stacked bar.
- **Category order**: use the natural order if one exists (age groups, Likert scale). Otherwise, sort by the value that matters. Put the most important category at the top. Put negative values on the left and positive values on the right.
- **Multiple series**: use them with caution. Each series makes one comparison harder. To compare two things, put them close together on a common baseline.
- **Axis or data labels**: if the trend matters, keep a light grey axis. If exact values matter, label the points and remove the axis. Do not show both.

Do not use these:

- **Pie and donut charts**. People cannot compare angles, areas, or arc lengths. Use a sorted horizontal bar chart, simple text, a 100% stacked bar, or a slopegraph.
- **3D**. It distorts values. The only exception is real three-dimensional data.
- **Secondary y-axis**. Label the second series directly, or put two graphs one above the other with a shared x-axis.
- **Different chart types or colors only for variety**. Keep the same form for the same kind of data in one deck or report.

## Step 3: Remove clutter

Each element adds cognitive load. Test each element: if you remove it, does the audience lose something? If not, remove it. If an element is necessary but not part of the message, make it light grey.

Remove or reduce these defaults of the plotting tool, in this order:

1. Chart border and background color. White space separates the chart from other content.
2. Gridlines. If you must keep them, make them thin and light grey.
3. Data markers on each point of a line. Keep markers only on points that you discuss.
4. Axis label noise: trailing zeros, unnecessary decimals, and the axis line when the labels already align. Make diagonal text horizontal by abbreviating labels or by switching to horizontal bars. Rotated text takes longer to read: 52% longer at 45 degrees and 205% longer at 90 degrees.
5. The legend. Label each series directly at the end of the line or next to the bar, in the color of the series.
6. Color variance. Use one consistent color, then add emphasis in step 4.

Keep these, because they are not clutter:

- Units on each number: `$`, `%`, and thousands separators. Use the decimal mark and the thousands separator of the language of the visual: "2,9" and "2.464" in Spanish, "2.9" and "2,464" in English.
- A chart title and axis titles (see step 5).

Use the Gestalt principles to remove more elements:

- **Proximity**: put labels next to the data that they describe.
- **Similarity**: give a label the same color as its data. Use color across a table row instead of borders.
- **Enclosure**: use light shading to separate a region, for example a forecast period.
- **Closure** and **continuity**: the chart looks complete without a border or an axis line.
- **Connection**: use lines only to connect ordered data, such as time.

Layout:

- Left-align text. Do not center-align text. Put elements on clean vertical and horizontal lines.
- Keep white space. Keep margins empty. Do not stretch a visual to fill the space. Do not add data because space is free.
- If one thing is very important, make it the only thing on the page.
- If the reader must compare many items, add a summary metric, such as a rank, so that the reader does not compute it.

## Step 4: Focus attention

Readers see preattentive attributes before they read: color, size, position, bold, enclosure, added marks. An audience often gives a visual only 3 to 8 seconds, so the emphasis must carry the message in that time. Use emphasis on at most about 10% of the visual. If everything is different, nothing stands out.

Method:

1. Make everything grey first.
2. Choose what the audience must see. Give only that element a strong color, more line thickness, a data marker, a data label, or bold text. For the single most important item, combine several of these. If the message has two parts, for example a fall and a later rise, emphasize only the part that the title states, or make two charts.
3. Make sure that the key point is the element with the most contrast. Count the elements that have a strong color, bold text, or a large size. If an element that is not the key point competes with it, make that element grey.

Color rules:

- Use grey, not black, for the base, because color stands out more against grey. Use one bold color for emphasis. Blue is a good default: it avoids most colorblind problems and prints well in black and white.
- Use color only when it has a purpose. Do not accept the tool default palette.
- Do not use a rainbow palette or one color per category. For magnitude, use the saturation of one color.
- Use color consistently. If a category has a color on one slide, keep that color on all slides. Do not use that color for something else.
- Do not use red and green together, because about 8% of men are colorblind. For positive and negative, use blue and orange. Alternatively, add a second cue: bold, a `+` or `−` sign, or saturation.
- Match the tone. Use muted colors for a serious topic and bright colors for a light topic.
- With brand colors, use one or two brand colors for emphasis and grey for the rest. If the brand color has low contrast, use bold black or another color for emphasis.
- Prefer a white background. On a dark background, reverse the logic: black is the base, white stands out, and a bright color such as yellow works for emphasis.

Size and position:

- Size shows importance. Give items of equal importance equal size.
- Readers scan from the top left in a "z" pattern. Put the most important item (the takeaway or the call to action) at the top. Put the chart title, legend, and axis titles at the top left, so that the reader knows how to read the chart before the data.

Text emphasis:

- Prefer bold. Use italics for mild emphasis. Do not underline.
- Use uppercase only for short labels.
- Do not change the font to show emphasis.
- Use one font size for all text, except where you decide otherwise: a larger title, a smaller footnote.
- Use dark grey, not black, for the title.

## Step 5: Design for the audience

Text explains what the visual cannot:

- Give every chart a title and every axis a title. Exceptions are very rare. Capitalize only the first word of a title.
- Write the conclusion in words. Two readers can take different conclusions from the same chart.
- Use an action title on a slide or chart: "Estimated 2015 spending is above budget", not "2015 Budget".
- Give the words in the title and the data that they name the same color, so that the reader connects them.
- Annotate important points on the chart: the reason for a peak, an external event, a nuance. Use two or three annotations at most in the whole figure. In small multiples, use at most one per panel, of the same kind in every panel. Leave a panel without an annotation if the event does not happen in it. The last month of the data is not an event. Each one must give information that the title and the axes do not give. Delete an annotation that repeats a value that the axis shows or a fact that the title states.
- Put each label and annotation next to the data that it describes, without an arrow. If there is no space, shorten the text, move it, or delete it. Use a leader line only as a last resort: thin, grey, and with no arrowhead. Arrows add marks that compete with the data, and many arrows make a chart look like a diagram.
- Make each number in a title or an annotation compare like with like: a month with a month, an average with an average, the same period length. A peak month against a yearly average exaggerates the change.
- Put the data source and notes in a small grey footnote at the bottom.

Keep it simple:

- Use simple words and short sentences. Define specialized terms, and spell out each acronym at first use.
- The chart carries the message, and the text supports it. A data label is one value or a name of at most three words. An annotation has at most about ten words, in one or two lines. Delete the words that the chart already shows, such as a year on the axis or the unit in the subtitle.
- Use one consistent, easy-to-read font.
- Summarize when the audience does not need the detail. Move the detail to an appendix.
- Round numbers to the precision that the audience needs.
- Group many rows under labeled super-categories, for example age, income, or region.

Polish matters: readers judge a careful design as easier to use and tolerate its problems more. Before you deliver, recheck color, alignment, and white space.

If the audience is used to an old format, show the old and new versions side by side and state the benefits of the new version.

## Step 6: Tell the story

Structure every communication with a beginning, a middle, and an end.

- **Beginning**: the setting, the main character (the audience), the imbalance (what changed or what is the problem), and the desired state. Tension between "what is" and "what could be" makes the audience care.
- **Middle**: background, comparisons, examples, data that shows the problem, the cost of no action, the options, and the benefits of your solution. Frame it in terms of what motivates the audience.
- **End**: a clear call to action. Tie it back to the problem from the beginning.

Order:

- **Chronological**: use it when you must build credibility or when the audience cares about the process.
- **Lead with the ending**: use it when the audience trusts you and wants the answer. Start with the call to action, then give the support.

Repetition: tell the audience what you will tell them, tell them, then summarize. In a deck, use an executive summary at the start and a recap with the actions at the end. For a recurring report, put the story first and treat the report tables as the appendix.

Presentation versus document:

- **Live**: show one point at a time. Show the empty chart first, with only the axes. Then add or highlight one series per slide. Keep the base visual and the category order the same, and move only the emphasis. Animate only with appear and disappear, never with fly-in or fade effects.
- **Written or sent after the meeting**: use one fully annotated visual that explains itself without a speaker. Write the "so what" of each slide or section in words.
- One version for both uses serves neither. Make the live steps and a final annotated version.
- Do not put a full table on a slide. Show the point. Put the table in the appendix.

**Spaghetti graph** (many lines that overlap):

- Highlight one line at a time and make the others grey.
- Alternatively, split the lines into small charts. Stack them vertically with a shared x-axis to compare trends, or place them side by side with a shared y-axis to compare values.
- Give all small charts the same y scale, because readers compare the height of the panels before they read the ticks. If the values differ so much that a shared scale flattens some panels, choose by the message:
  - The message is about levels: keep the shared scale, or split the panels into two figures by magnitude.
  - The message is about timing or shape, such as when payments stopped: plot each series as a percent of its own maximum, on one shared 0 to 100% scale. Put the real total in each panel title, and say "percent of its own maximum" in the subtitle. If the maximum is one isolated value, such as a single unusual month, name it in the panel title, because it pushes the rest of the series down.
- Alternatively, combine the two: small charts, each with one highlighted line and the others grey. This is dense, so use it for a document, not a live talk.
- Ask whether the audience needs all categories and all periods. Show less data if possible.

## Final checks

If you can render the visual, render it to an image and inspect the image. Describe where the eye goes first, what a new reader sees, and what questions the reader can have. To choose between two designs, change one thing at a time, render both, and keep the one that makes the message clearer.

Before you deliver, make sure that each item is true:

- [ ] You can say the Big Idea in one sentence, and the visual supports it.
- [ ] The chart type is the simplest that shows the point. No pie, donut, 3D, or secondary y-axis.
- [ ] Bar charts start at zero. Time intervals are equal. Lines connect only continuous data.
- [ ] No border, heavy gridlines, default markers, diagonal text, or legend that a direct label can replace.
- [ ] Everything is grey except the one point of emphasis, and the key point has the most contrast.
- [ ] Chart title (an action title where possible), axis titles, units, and source are present.
- [ ] Two or three annotations at most, each next to its data, with no arrows.
- [ ] Text is left-aligned and elements align on clean lines. Margins are empty.
- [ ] Colors are consistent across all visuals and safe for colorblind readers.
- [ ] Deck: the slide titles alone tell the story (horizontal logic). Each slide's title, text, and visual support one point (vertical logic).
- [ ] Deck: write down the main point of each slide. The list matches the storyboard (reverse storyboarding).
- [ ] For a live presentation, slides are sparse. For a document, the text explains the "so what" without a speaker.

## Gotchas

- Numbers that you write in a title, an annotation, or a note are easy to get wrong. Compute each one in code from the data, and do not do the arithmetic in your head.
- Text that fits in the code can be clipped or can overlap the data in the rendered image. After each render, look for cut titles, labels on top of lines, and labels that touch each other. In matplotlib, also run this check before you save, and move or shorten each text that it prints. It finds most overlaps, but not a line that crosses a text box between two data points:

  ```python
  from matplotlib.text import Text
  fig.canvas.draw()
  r = fig.canvas.get_renderer()
  texts = [t for t in fig.findobj(Text) if t.get_visible() and t.get_text().strip()]
  boxes = [t.get_window_extent(r) for t in texts]
  for i, a in enumerate(boxes):
      for t, b in zip(texts[i + 1:], boxes[i + 1:]):
          if a.overlaps(b):
              print("text overlap:", texts[i].get_text(), "|", t.get_text())
  for ax in fig.axes:
      for line in ax.get_lines():
          pts = ax.transData.transform(line.get_xydata())
          for t, b in zip(texts, boxes):
              if t.axes is ax and any(b.contains(x, y) for x, y in pts):
                  print("text on line:", t.get_text())
  ```
