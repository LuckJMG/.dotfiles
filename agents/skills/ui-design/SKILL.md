---
name: ui-design
description: Base rules for the visual design of user interfaces. Use when you design, build, style, or review a web page, app screen, component, form, landing page, or dashboard layout, in any stack (HTML/CSS, Tailwind, React, Vue, Svelte, Flutter, native). Covers the design process, visual hierarchy, spacing and sizing scales, typography, color palettes, depth and shadows, images, and finishing touches. For charts and data visuals, use it together with the data-storytelling skill.
metadata:
  sources: '"Refactoring UI" by Adam Wathan and Steve Schoger'
---

# UI design

These rules give a developer concrete tactics to make an interface look designed without artistic talent. The base idea: most "good looks" come from hierarchy, spacing, and a fixed system of values, not from decoration.

Use the sections in this order when you design from zero. When you review an existing UI, use the checklist at the end.

## 1. Process

1. **Start with a feature, not a layout.** Do not start with the navigation bar, sidebar, or page shell. Design one real feature first, for example "search for a flight". The shell decisions come after you design a few features.
2. **Detail comes later.** Do not choose typefaces, shadows, or icons in the first pass.
3. **Design in grayscale first.** Spacing, contrast, and size must carry the hierarchy. Add color after the hierarchy works.
4. **Do not over-invest in mockups.** Sketches and wireframes are disposable. Build the real thing early.
5. **Work in short cycles.** Design a simple version of one feature, build it, fix the problems you find in the working UI, then go to the next feature. Do not try to solve every edge case in the abstract.
6. **Be a pessimist.** Do not show functionality that you are not ready to build. Design the smallest useful version first. Design "nice-to-have" parts later.

### Choose a personality

Decide the feel before you pick styles. A few concrete factors set it:

| Factor | Formal or elegant | Neutral | Playful |
|---|---|---|---|
| Font | Serif | Neutral sans-serif | Rounded sans-serif |
| Color | Gold, dark tones | Blue ("nobody complains about blue") | Pink, bright tones |
| Border radius | None | Small | Large |
| Language | Impersonal, official | Plain | Casual, friendly |

Keep the border radius consistent. Do not mix square and rounded corners in one interface. If you do not know the right personality, look at sites that the target users visit. Do not copy direct competitors.

### Limit your choices

Define a fixed set of values before you design, and pick only from that set. Make systems for:

- Font size, font weight, line height
- Color
- Margin, padding, width, height
- Box shadow, border radius, border width, opacity

To pick from a scale, use elimination. Guess the best value, then try the values on each side. If the middle value wins, stop. If an outer value wins, repeat with that value in the middle.

Do not make the same minor decision twice. When you make a new decision, add it to the system. In Tailwind or a design token file, the system already exists. Use its values and do not add arbitrary values.

## 2. Hierarchy

Visual hierarchy is the most effective tool to make a UI feel designed. If all elements compete for attention, the UI looks noisy.

- **Size is not everything.** Do not use font size alone for hierarchy. Use font weight and color too.
- **Text colors:** use two or three.
  - Dark color for primary content (a headline)
  - Grey for secondary content (a date)
  - Lighter grey for tertiary content (a copyright notice)
- **Font weights:** two are usually enough in UI work.
  - Normal: 400 or 500
  - Emphasis: 600 or 700
  - Do not use weights under 400 for UI text. To de-emphasize, use a lighter color or a smaller size.
- **No grey text on colored backgrounds.** Grey works on white because it reduces contrast. On a color, do not use grey or white with opacity. Hand-pick a color with the same hue as the background, and adjust saturation and lightness.
- **Emphasize by de-emphasizing.** If the main element does not stand out, make the competing elements softer. Example: give inactive nav items a softer color. Remove the background color of a sidebar that competes with the content.
- **Labels are a last resort.** Do not default to the `label: value` format.
  - If the format or context makes the data clear, remove the label (an email, a phone number, a price).
  - Combine label and value: "12 left in stock", not "In stock: 12". "3 bedrooms", not "Bedrooms: 3".
  - If a label is necessary (a dashboard), make it secondary: smaller, lower contrast, or lighter weight.
  - If users scan for the label (a technical spec sheet), emphasize the label. Keep the value only slightly lighter.
- **Separate visual hierarchy from document hierarchy.** Choose `h1`–`h6` for semantics, then style them for the visual hierarchy. Section titles often act as labels and must be small. If the content explains itself, you can hide the title visually and keep it for screen readers.
- **Balance weight and contrast.** Heavy elements, for example solid icons next to text, feel emphasized. Give them a softer color. Thin elements, for example 1px borders in a soft color, feel too weak. Make them wider, not darker.
- **Actions follow a pyramid.** A page has one primary action, a few secondary actions, and some tertiary actions.
  - Primary: solid, high-contrast background.
  - Secondary: outline style or low-contrast background.
  - Tertiary: link style.
- **Destructive is not automatically primary.** If a delete action is not the main action on the page, give it a secondary or tertiary style. Use the big red style on the confirmation step, where it is the primary action.

## 3. Layout and spacing

- **Start with too much white space, then remove it.** Space that looks like "a little too much" for one element is "just enough" in the full UI. A dense UI (a dashboard) is permitted, but make it a deliberate decision.
- **Use a non-linear spacing and sizing scale.** No two adjacent values must be closer than about 25%. Use a base of 16px. Example scale in px:

  `4 8 12 16 24 32 48 64 96 128 192 256 384 512 640 768`

  The Tailwind default spacing scale follows this idea.
- **Do not fill the whole screen.** If the content needs 600px, use 600px. Do not make an element full-width only because the navigation is full-width.
- **Design mobile first.** Start with a canvas of about 400px. Then adjust for large screens.
- **Use columns, not width.** If a narrow element looks unbalanced in a wide layout, split the content into columns. Example: put the help text for a form in a separate column. Keep the form at its best width.
- **Grids are overrated.** Not all elements must be fluid.
  - Give a sidebar a fixed width that fits its content. Let the main area flex.
  - Give a card a `max-width`, not a column count. Shrink it only when the screen is narrower than that `max-width`.
  - Do not use percentages for a size unless you want it to scale.
- **Relative sizing does not scale.** Do not tie headline size to body size with `em`. Large elements must shrink faster than small elements on small screens. Inside a component, do not tie padding to font size. A large button needs more generous padding, and a small button needs tighter padding.
- **Avoid ambiguous spacing.** If spacing alone connects a group, put more space around the group than inside it. Check these cases:
  - Form: space between a label and its input < space between form groups.
  - Article: space above a heading > space below it.
  - List: space between items > line spacing inside one item.
  - Horizontal groups of elements.

## 4. Text

- **Use a hand-crafted type scale.** Modular scales give fractional values and too few UI sizes. Example scale in px:

  `12 14 16 18 20 24 30 36 48 60 72`

  Define sizes in `px` or `rem`. Do not use `em` for the scale, because nested elements then compute values outside the scale.
- **Use good fonts.**
  - For UI text, use a neutral sans-serif. If you do not trust your taste, use the system font stack: `-apple-system, Segoe UI, Roboto, Noto Sans, Ubuntu, Cantarell, Helvetica Neue`.
  - Ignore typefaces with fewer than five weights. On Google Fonts, filter for 10+ styles.
  - For main UI text, do not use condensed typefaces with a short x-height.
  - Prefer popular fonts. Look at the fonts of well-designed sites.
- **Line length: 45–75 characters.** Use a width of 20–35em on paragraphs. If the content area is wider (images, components), still limit the paragraph width.
- **Align by baseline, not center.** When a line mixes font sizes, align the text on its baseline (`align-items: baseline`).
- **Line height is proportional.**
  - Narrow text: about 1.5. Wide text: up to 2.
  - Small text needs a taller line height. Large headlines can use a line height of 1.
- **Not every link needs a color.** In paragraph text, make links stand out. In a UI where most things are links, use a heavier weight or darker color. For ancillary links, show the underline or color only on hover.
- **Align for readability.**
  - Left-align text in left-to-right languages.
  - Center only headlines and short blocks of two or three lines. If one centered block is too long, shorten the text.
  - Right-align numbers in tables.
  - If you justify text, enable hyphenation (`hyphens: auto`).
- **Letter spacing.** Usually, keep the typeface default. Tighten letter spacing for large headlines set in a wide family. Increase letter spacing for all-caps text. Do not use headline fonts at small sizes.

## 5. Color

- **Use HSL, not hex.** Hue (0–360°), saturation, and lightness match how people see color. Do not confuse HSL with HSB in design tools.
- **You need more colors than you think.** A five-color generated palette is not enough. A complex UI can need up to ten colors with 5–10 shades each:
  - **Greys:** 8–10 shades. Most of a UI is grey. Do not use true black. Start with a very dark grey.
  - **Primary:** one or two colors, 5–10 shades each. Use very light shades for tinted backgrounds and dark shades for text.
  - **Accents:** colors for new features and semantic states (red for destructive, yellow for warning, green for positive). Use multiple shades, but use them sparingly.
- **Define shades up front.** Do not use `lighten()` or `darken()` functions on the fly. Build a 100–900 scale:
  1. Pick the base (500). A good base works as a button background.
  2. Pick the darkest (900, for text) and the lightest (100, for a tinted background). An alert component is a good place to test both.
  3. Fill 700 and 300, then 800, 600, 400, and 200.
  4. For greys, the darkest is the darkest text color, and the lightest is a subtle off-white background.
  5. Adjust by eye. Then do not add new shades often.
- **Do not let lightness kill saturation.** As lightness moves away from 50%, increase saturation, or the shade looks washed out.
- **Rotate hue to change brightness.** Hues have different perceived brightness. Bright hues are near 60°, 180°, and 300°. Dark hues are near 0°, 120°, and 240°. To lighten a color, rotate toward the nearest bright hue. To darken it, rotate toward the nearest dark hue. Do not rotate more than 20–30°. Example: darker yellow shades rotate toward orange so they do not look brown.
- **Greys do not have to be grey.** Add a little blue for cool greys or yellow/orange for warm greys. Increase the saturation at the light and dark ends.
- **Accessible does not have to mean ugly.** WCAG requires a contrast ratio of 4.5:1 for normal text (under about 18px) and 3:1 for large text.
  - If white text on a color needs a very dark background that steals attention, flip the contrast: use dark colored text on a light colored background.
  - For colored secondary text on a dark colored panel, rotate the hue toward a bright hue (cyan, magenta, yellow) to get contrast without going near white.
- **Do not use color alone.** Add an icon or text for meaning (an up or down arrow on a metric). In graphs, use differences in lightness instead of only different hues. Color must support a message that the design already gives.

## 6. Depth

- **Light comes from above.**
  - Raised element: make the top edge lighter (top border or inset shadow with a small positive y-offset). Add a small, dark, sharp shadow below it (small y-offset, a few pixels of blur). Hand-pick the light color. White with opacity removes saturation.
  - Inset element (well, text input, checkbox): make the bottom edge lighter. Add a small dark inset shadow at the top.
  - Do not try to look photo-realistic.
- **Shadows show elevation.** A small, tight shadow means slightly raised (a button). A medium shadow means floating (a dropdown). A large, soft shadow means close to the user (a modal). Think of the position on the z-axis first, then choose the shadow.
- **Make an elevation system of about five shadows.** Define the smallest and largest first, then fill the middle linearly.
- **Use shadows for interaction.** Increase the shadow when the user drags an item. Decrease or remove it when the user presses a button.
- **Shadows can have two parts.**
  - Large and soft, with a large y-offset and blur: the direct light shadow.
  - Tight and dark, with a small offset and blur: the ambient shadow under the object.
  - Make the tight shadow weaker at higher elevations. It is almost invisible at the highest level.
- **Flat designs can have depth.** A lighter element feels raised. A darker element feels inset. Solid shadows with a short y-offset and no blur keep a flat look.
- **Overlap elements to make layers.** Let a card cross the line between two backgrounds, or be taller than its parent. When images overlap, give them an "invisible border" in the background color.

## 7. Images

- **Use good photos.** Hire a photographer or use quality stock photos (for example Unsplash). Do not design with placeholders and plan to replace them with phone photos later.
- **Text on images needs consistent contrast.** Reduce the dynamics of the image:
  - Add a semi-transparent overlay (black for light text, white for dark text).
  - Lower the image contrast and adjust the brightness.
  - Colorize the image: lower the contrast, desaturate, then add a solid fill with `multiply` blend mode.
  - Add a text shadow as a subtle glow: large blur, no offset.
- **Everything has an intended size.**
  - Do not scale up icons drawn for 16–24px. Put a small icon inside a colored shape.
  - Do not scale down a full screenshot. Take it at a smaller screen size, use a partial screenshot, or draw a simplified version of the UI.
  - Do not scale down a large logo for a favicon. Redraw a simple version at the target size.
- **Control user-uploaded content.**
  - Show images in fixed containers and crop them (`object-fit: cover` or `background-size: cover`).
  - To stop an image from bleeding into a similar background, use a subtle inner box shadow or a semi-transparent inner border, not a solid border.

## 8. Finishing touches

- **Supercharge the defaults.** Replace bullets with icons (checkmarks, arrows, or icons specific to the content). Make testimonial quote marks large and colored. Give links a custom style. Give checkboxes and radio buttons a brand color for the selected state.
- **Add accent borders.** Put a colored border on the top of a card, on an active nav item, on the side of an alert, under a headline, or across the top of the layout.
- **Decorate backgrounds.** Change the background color of a panel or section. Use a gradient with two hues not more than about 30° apart. Use a subtle repeating pattern or a simple shape. Keep the contrast low.
- **Do not overlook empty states.** If a feature depends on user content, design the empty state first. Add an image or illustration and make the call-to-action prominent. Hide tabs and filters that do nothing without content.
- **Use fewer borders.** To separate elements, use one of these instead:
  - A box shadow (works best when the element and the background have different colors)
  - Two different background colors
  - More spacing
- **Think outside the box.** A dropdown can have sections, columns, supporting text, and icons. A table can combine related columns that do not need sorting, and can include images and color. Important radio buttons can become selectable cards.

## Review checklist

Use this list to review an existing UI. Report each problem with the rule it breaks and a concrete fix.

1. Is there one clear primary action? Do secondary and tertiary actions have weaker styles?
2. Is hierarchy made with weight and color, not only with size?
3. Are there grey text on a color, or white text with opacity?
4. Are there `label: value` pairs that can lose the label or combine with the value?
5. Do all spacing, font size, color, and shadow values come from a fixed scale?
6. Is there more space between groups than inside groups?
7. Is there enough white space? Is a dense layout a deliberate choice?
8. Are elements wider than their content needs? Are paragraphs within 45–75 characters?
9. Is mixed-size text aligned by baseline? Is long text left-aligned and are table numbers right-aligned?
10. Does each color have a fixed shade scale, with no on-the-fly `lighten()` or `darken()`?
11. Does text meet WCAG contrast (4.5:1 normal, 3:1 large)? Does any meaning depend on color alone?
12. Do shadows match the elevation of each element? Is the border radius consistent?
13. Are there too many borders?
14. Are icons, screenshots, and logos shown at their intended size?
15. Is the empty state designed?
