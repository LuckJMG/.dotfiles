---
name: ui-design
description: Visual design rules for user interfaces. Use when you design, build, style, polish, or review a web page, app screen, component, menu, form, animation, landing page, or dashboard layout in any stack (HTML/CSS, Tailwind, React, Vue, Svelte, Flutter, native), also when the user only says "make it look better", "it looks amateur", "clean up the UI", or "something feels off". Covers hierarchy, spacing and sizing scales, typography, color palettes, depth, images, icons, motion, loading, and finishing touches.
metadata:
  sources: |-
    "Refactoring UI" by Adam Wathan and Steve Schoger
    "It's hard to justify Tahoe icons" by Niki Tonsky (https://tonsky.me/blog/tahoe-icons/)
    "Icons in Menus Everywhere" by Jim Nielsen (https://blog.jim-nielsen.com/2025/icons-in-menus/)
    "Every Frame Perfect" by Niki Tonsky (https://tonsky.me/blog/every-frame-perfect/)
---

# UI design

Most of what makes an interface look designed is hierarchy, spacing, and a fixed system of values, not decoration.

- To design a new interface, follow the sections in order.
- To review or polish an existing interface, go to the [review checklist](#review-checklist) first. Read a section only for the problems that you find.

## 1. Process (new designs only)

1. Start with one real feature, for example "search for a flight". Do not start with the navigation or the page shell. You need a few features before you can decide the shell.
2. Design in grayscale first. Then spacing, contrast, and size must carry the hierarchy. Add color after the hierarchy works.
3. Build the real thing early and fix design problems in the working UI.
4. Do not show functionality that you are not ready to build. Design the smallest useful version first, so that you always have something to ship.

**Personality.** Decide the feel before you pick styles:

| Factor | Formal | Neutral | Playful |
|---|---|---|---|
| Font | Serif | Neutral sans-serif | Rounded sans-serif |
| Color | Gold, dark tones | Blue | Pink, bright tones |
| Border radius | None | Small | Large |
| Language | Impersonal | Plain | Casual |

Use one border radius style in the whole interface. Mixed square and rounded corners look worse than either one.

**Systems.** Define a fixed set of values before you design, and pick only from it: font size, font weight, line height, color, margin, padding, width, height, shadow, border radius, border width, opacity. If the project has a design system or Tailwind config, use its values and do not add arbitrary ones.

## 2. Hierarchy

If all elements compete for attention, the interface looks noisy. Hierarchy is the strongest tool to make it look designed.

- Make hierarchy with font weight and color, not only with size. Size alone makes primary text too large and secondary text too small.
- Use two or three text colors: dark for primary, grey for secondary, lighter grey for tertiary.
- Use two font weights: 400 or 500 for normal text, 600 or 700 for emphasis. Do not use weights under 400 in UI text. To de-emphasize, use a lighter color or a smaller size.
- On a colored background, do not use grey text or white text with opacity. They look washed out or disabled. Hand-pick a color with the same hue as the background and adjust saturation and lightness.
- If the main element does not stand out, de-emphasize the elements that compete with it. For example, give inactive nav items a softer color, or remove the background of a competing sidebar.
- Avoid the `label: value` format. Labels give each value equal weight.
  - If the format or context makes the data clear (email, phone, price), remove the label.
  - Combine the label and the value: "12 left in stock", not "In stock: 12".
  - If a label is necessary, as on a dashboard, make it smaller, lighter, or lower contrast than the value.
  - If users scan for the label, as on a spec sheet, make the label darker and the value slightly lighter.
- Choose `h1`–`h6` for semantics, not for size. Section titles often act as labels and must be small. If the content explains itself, hide the title visually and keep it for screen readers.
- Heavy elements, such as solid icons next to text, feel emphasized. Give them a softer color. Thin elements, such as a 1px border in a soft color, feel too weak. Make them wider, not darker.
- Actions follow a pyramid: one primary action (solid, high contrast), a few secondary actions (outline or low contrast), and tertiary actions (link style).
- A destructive action is not automatically primary. If it is not the main action of the page, give it a secondary or tertiary style. Use the big red style on the confirmation step, where it is the primary action.

## 3. Layout and spacing

- Start with too much white space, then remove it. Space that looks like "a little too much" for one element is "just enough" in the full interface. A dense layout, such as a dashboard, is permitted, but make it a deliberate choice.
- Use a spacing and sizing scale with no two adjacent values closer than about 25%, because a few pixels matter at small sizes and do not matter at large ones. Example scale in px, from a 16px base:

  `4 8 12 16 24 32 48 64 96 128 192 256 384 512 640 768`

- Do not fill the whole screen. If the content needs 600px, use 600px. Do not make an element full-width only because the navigation is full-width.
- Build the mobile layout first, at about 400px wide, then adjust for large screens.
- If a narrow element looks unbalanced in a wide layout, split the content into columns. Do not make the element wider. For example, put the help text of a form in a separate column.
- Not all elements must be fluid. Give a sidebar a fixed width that fits its content and let the main area flex. Give a card a `max-width` and shrink it only when the screen is narrower. Do not use percentages unless you want the element to scale.
- Do not tie sizes together with relative units. Large elements must shrink faster than small ones on small screens, so `2.5em` headlines do not work at every size. A large button needs more generous padding than a proportionally scaled one, and a small button needs tighter padding.
- If only spacing groups elements, put more space around a group than inside it:
  - Form: label-to-input space < space between form groups.
  - Article: space above a heading > space below it.
  - List: space between items > line spacing inside one item.

## 4. Text

- Show only the text that the user needs to act. Use short descriptive labels, and no acronyms or internal names. Standard units, such as KB/s, are fine. Put each error message next to the input that caused it. Extra text hides the content that matters.
- Use a hand-picked type scale. A modular scale gives fractional values and too few UI sizes. Example scale in px:

  `12 14 16 18 20 24 30 36 48 60 72`

  Define sizes in `px` or `rem`, not `em`. With `em`, nested elements compute sizes outside the scale.
- For UI text, use a neutral sans-serif. The default is the system font stack: `-apple-system, Segoe UI, Roboto, Noto Sans, Ubuntu, Cantarell, Helvetica Neue`.
- When you pick a font, ignore typefaces with fewer than five weights, because they are usually made with less care. Do not use condensed typefaces with a short x-height for UI text. Prefer popular fonts.
- Keep paragraphs at 45–75 characters per line, with a width of 20–35em. Limit the paragraph width even when the content area is wider.
- When a line mixes font sizes, align the text on its baseline, not its center.
- Line height depends on width and size. Narrow text can use 1.5, wide text needs up to 2. Small text needs more line height, and a large headline can use 1.
- In a paragraph, make links stand out. In an interface where most elements are links, use a heavier weight or darker color. For secondary links, show the underline or color only on hover.
- Center only headlines and blocks of two or three lines. If one centered block is too long, shorten the text. Right-align numbers in tables. If you justify text, enable hyphenation.
- Tighten letter spacing for large headlines set in a family with wide spacing. Increase letter spacing for all-caps text, because all-caps letters have fewer distinguishing shapes.

## 5. Color

- Work in HSL (hue, saturation, lightness), because it matches how people see color.
- A palette needs more colors than a five-color generator gives:
  - **Greys:** 8–10 shades. Most of an interface is grey. Do not use true black. Start with a very dark grey.
  - **Primary:** one or two colors with 5–10 shades each. Very light shades tint backgrounds, and dark shades color text.
  - **Accents:** colors for new features and states (red for destructive, yellow for warning, green for positive), with several shades each. Use them sparingly.
- Define shades up front. Do not generate them with `lighten()` or `darken()`, because that gives many near-identical colors. Build a 100–900 scale:
  1. Pick the base (500). A good base works as a button background.
  2. Pick the darkest (900, for text) and the lightest (100, for a tinted background). An alert component is a good place to test both.
  3. Fill 700 and 300, then 800, 600, 400, and 200.
  4. For greys, the darkest is the darkest text, and the lightest is a subtle off-white background.
  5. After that, add new shades only rarely.
- As lightness moves away from 50%, increase saturation, or the shade looks washed out.
- Hues have different perceived brightness: √(0.299r² + 0.587g² + 0.114b²) / 255. Bright hues are near 60°, 180°, and 300°, and dark hues are near 0°, 120°, and 240°. To lighten a color without losing intensity, rotate the hue toward the nearest bright hue. To darken it, rotate toward the nearest dark hue. Do not rotate more than 20–30°. For example, rotate darker yellow shades toward orange, so that they do not look brown.
- Greys can carry a little color: blue for a cool feel, yellow or orange for a warm feel. Increase the saturation at the light and dark ends.
- WCAG requires a contrast ratio of 4.5:1 for normal text and 3:1 for large text (about 18px and up).
  - If white text on a color needs a dark background that steals attention, flip the contrast: dark colored text on a light colored background.
  - For colored secondary text on a dark colored panel, rotate the hue toward a bright hue (cyan, magenta, yellow) to get contrast without going near white.
- Do not use color alone to give meaning. Add an icon or text, such as an arrow on a metric. In graphs, use differences in lightness, not only different hues.

## 6. Depth

- Light comes from above.
  - Raised element: make the top edge lighter with a top border or an inset shadow with a small positive y-offset, and add a small, dark, sharp shadow below. Hand-pick the light color, because white with opacity removes saturation.
  - Inset element (well, input, checkbox): make the bottom edge lighter and add a small dark inset shadow at the top.
- Shadows show elevation. Small and tight: slightly raised (button). Medium: floating (dropdown). Large and soft: closest to the user (modal). Choose the position on the z-axis first, then the shadow.
- Define about five shadows: the smallest and the largest first, then fill the middle linearly.
- Use shadows for interaction: a larger shadow when the user drags an item, a smaller or no shadow when the user presses a button.
- A good shadow often has two parts: a large, soft one with a large y-offset (direct light) and a tight, dark one with a small offset (ambient shadow). Make the tight one weaker at higher elevations.
- Flat designs can have depth: a lighter element feels raised and a darker one feels inset. A solid shadow with a short y-offset and no blur keeps the flat look.
- Overlap elements to make layers. Let a card cross the line between two backgrounds, or be taller than its parent. Give overlapping images a border in the background color, so that they do not clash.

## 7. Images

- To put text on a photo, reduce the dynamics of the image: a semi-transparent overlay (black for light text, white for dark text), lower image contrast, a colorized image (lower contrast, desaturate, solid fill with `multiply`), or a text shadow with a large blur and no offset.
- Do not scale down a full screenshot, because the text becomes unreadable. Take it at a smaller screen size, use a partial screenshot, or draw a simplified version of the interface.
- Do not scale down a large logo for a favicon. Redraw a simple version at the target size.
- Show user-uploaded images in fixed containers and crop them (`object-fit: cover`). If an image bleeds into a similar background, use a subtle inner box shadow or a semi-transparent inner border, not a solid border.

## 8. Icons

An icon must help the user find an item faster or understand it faster. If it does neither, leave it out. An icon that only fills a space adds something to parse.

- The default for a menu item, a list row, or a button with a text label is no icon. Do not give an icon to each item of a menu, because an icon stands out only when its neighbors have none.
- Add an icon in these cases:
  - The item is one of the few that users look for most, such as Save or Share in a long menu.
  - A picture explains the result faster than words, such as window positions, text alignment, or layout options. In that case, all options of the group can have one.
- Use a metaphor that users already know: a common object (trash can for Delete), a widely used symbol, or a simple diagram of the result. Test it: hide the label and ask what the icon means. If the answer is not clear, use no icon. Many verbs, such as Open, have no good metaphor.
- Use one icon for one action in the whole product. The toolbar, the menu, and the context menu show the same icon for the same action. Do not use one icon for two different actions.
- Do not make two meanings depend on a small difference, such as stroke width, fill, an arrow angle, or a folded corner. Users read such variants as the same icon.
- Use the same metaphor for opposite actions, such as Undo and Redo, or Show and Hide. Do not mirror the icons of actions that are not opposites.
- Do not build a sentence from two symbols, such as a user plus a checkmark for "verify the user".
- Do not use letters as an icon next to a label, such as "Abc" or a "B" beside "Bold". In a menu, style the label itself: a bold "Bold", an italic "Italic".
- Do not use symbols that the interface already uses for something else: a submenu arrow, an ellipsis, a keyboard shortcut symbol, a checkmark, or password dots.
- For a menu item that turns a state on or off, use a checkmark for "on" and nothing for "off", with a fixed label. Do not add a second icon. If the label changes instead, such as Check and Uncheck, the icon must match the label.
- An icon-only button is for a widely known symbol. Give it a tooltip and an accessible name. If the symbol fails the hidden-label test, show the label.
- Keep the labels of a menu on one left edge, so that the user can scan the first letters. If only some items have an icon or a checkmark, reserve the same column for all items.
- At 12–16px, use simple shapes with no inner detail. Render the icon at a size of its pixel grid, for example a 16px icon at 16px or 32px, because other sizes blur.
- Do not scale up icons drawn for 16–24px, because they look chunky. Put a small icon inside a colored shape.

## 9. Motion and loading

Each frame must be explainable: if someone takes a screenshot at any moment, you can say what it shows and why. Users cannot see the code, so they judge its quality by the interface, also between two states.

- Show no blank or white flash between screens. Set the background color of the theme before the first paint, or keep the old screen until the new one is ready.
- Do not show half-loaded content. For each region, such as a list or an image, show a placeholder, then the complete region at once. Independent regions can finish at different times.
- Do not let the layout move while content loads. Reserve the final size: `width` and `height` or `aspect-ratio` on media, a fixed height for late banners, and a placeholder with the size of the content.
- Do not let two parts of the screen contradict each other, such as "All synced" next to "Syncing…". Take both from the same state.
- Animate all parts of one change together, with the same start, duration, and easing. If a border animates, the picture inside it must not jump. If placeholder text moves, the cursor must move with it.
- Move an element that exists in both states directly from its old place to its new place. Do not fade out one copy while another copy appears in a different place.
- Do not animate something that did not change, because the motion tells the user that it did. If an animation does not explain a change, remove it.
- Test the middle, not only the start and the end. Pause or slow the animation (on the web, pause the items of `document.getAnimations()` and set `currentTime`), take screenshots at about 25%, 50%, and 75%, and explain each one. Also reverse the animation before it ends, and load the page on a slow network. If you cannot run the interface, read the code for each property that changes, and make sure that no property changes without the others.

## 10. Finishing touches

- Supercharge the defaults: one meaningful icon in place of the bullets of a short feature list, large colored quote marks on testimonials, custom link styles, brand-colored selected states on checkboxes and radio buttons.
- Add a colored accent border on the top of a card, an active nav item, the side of an alert, under a headline, or across the top of the layout.
- Decorate a background: a different color for a panel or section, a gradient of two hues not more than about 30° apart, or a subtle pattern or shape. Keep the contrast low.
- Design the empty state of a feature that depends on user content, because it is the first screen that a new user sees. Add an image and a prominent call to action. Hide tabs and filters that do nothing without content.
- Use fewer borders. Separate elements with a box shadow, two different background colors, or more space.
- Question the default shape of a component. A dropdown can have sections and columns. A table can combine related columns that do not need sorting. Important radio buttons can become selectable cards.

## Review checklist

Check each item. For each problem, read the section in parentheses for the fix.

1. Is there one clear primary action? Do secondary and tertiary actions have weaker styles? (section 2)
2. Is hierarchy made with weight and color, not only with size? (section 2)
3. Is there grey text or white text with opacity on a colored background? (section 2)
4. Are there `label: value` pairs that can lose the label or combine with the value? (section 2)
5. Do spacing, font size, color, and shadow values come from a fixed scale? (sections 1, 3, 4)
6. Is there more space between groups than inside groups? (section 3)
7. Is there enough white space? Is a dense layout a deliberate choice? (section 3)
8. Are elements wider than their content needs? Are paragraphs within 45–75 characters? (sections 3, 4)
9. Is mixed-size text aligned by baseline? Are table numbers right-aligned? (section 4)
10. Does each color have a fixed shade scale? (section 5)
11. Does text meet WCAG contrast? Does any meaning depend on color alone? (section 5)
12. Do shadows match the elevation of each element? Is the border radius consistent? (sections 1, 6)
13. Are there too many borders? (section 10)
14. Are icons, screenshots, and logos shown at their intended size? (sections 7, 8)
15. Is the empty state designed? (section 10)
16. Does each icon help the user find or understand its item? Does each one keep one meaning in the whole product? (section 8)
17. Do the labels of each menu share one left edge? (section 8)
18. Is each frame explainable between two states and during loading: no flash, no layout shift, no part out of sync? (section 9)

## Gotchas

- When you polish or review an existing interface, keep its content and features. Do not add buttons, links, badges, copy, or steps, such as a confirmation dialog, that the user did not ask for. The design must not show functionality that nobody built. Two corrections are permitted: remove an icon that does not help, and make contradictory status texts agree if the code shows which one is true. Report both. If the code does not show the true state, or the purpose of an unlabeled icon, do not guess. Leave it and ask the user.
- "Use fewer borders" applies to separation between containers. Inputs and outline buttons keep their border or inset style.
